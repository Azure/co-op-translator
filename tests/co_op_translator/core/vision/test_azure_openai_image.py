import asyncio
import base64
import json
from io import BytesIO
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, call, patch

import httpx
import pytest
from PIL import Image

from co_op_translator.config.llm_config.azure_openai import AzureOpenAIConfig
from co_op_translator.config.vision_config.config import VisionConfig
from co_op_translator.config.vision_config.provider import VisionProvider
from co_op_translator.core.llm.text_translator import ImageTextResponseError
from co_op_translator.core.project.translation.project_image_translation import (
    ProjectImageTranslationMixin,
)
from co_op_translator.core.vision.image_translator import ImageTranslator
from co_op_translator.core.vision.providers.azure import azure_openai as vision
from co_op_translator.utils.common import env_set_utils
from co_op_translator.utils.common.metadata_utils import is_image_up_to_date


@pytest.fixture
def config(monkeypatch):
    monkeypatch.setattr(env_set_utils, "_preferred_env_set_index", {})
    monkeypatch.delenv("CO_OP_TRANSLATOR_VISION_PROVIDER", raising=False)
    monkeypatch.delenv("AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME", raising=False)
    monkeypatch.delenv("AZURE_AI_SERVICE_API_KEY", raising=False)
    monkeypatch.delenv("AZURE_AI_SERVICE_ENDPOINT", raising=False)
    values = {
        "AZURE_OPENAI_ENDPOINT": "https://example.openai.azure.com/",
        "AZURE_OPENAI_API_KEY": "dummy",
        "AZURE_OPENAI_CHAT_DEPLOYMENT_NAME": "my-deployment",
        "AZURE_OPENAI_MODEL_NAME": "gpt-6.1-terra",
        "AZURE_OPENAI_API_VERSION": "2024-12-01-preview",
    }
    for key, value in values.items():
        monkeypatch.setenv(key, value)
    return values


@pytest.fixture
def client(config, monkeypatch):
    sdk = Mock()
    sdk.return_value.__enter__ = Mock(return_value=sdk.return_value)
    sdk.return_value.__exit__ = Mock(return_value=False)
    monkeypatch.setattr(vision, "OpenAI", sdk)
    return sdk


def response(lines, finish="stop", refusal=None):
    message = SimpleNamespace(content=json.dumps({"lines": lines}), refusal=refusal)
    return SimpleNamespace(
        choices=[SimpleNamespace(message=message, finish_reason=finish)]
    )


@pytest.mark.parametrize("selector", [None, "", "azure_openai"])
def test_default_does_not_require_ocr_credentials(client, monkeypatch, selector):
    if selector is not None:
        monkeypatch.setenv("CO_OP_TRANSLATOR_VISION_PROVIDER", selector)
    assert VisionConfig.get_available_provider() == VisionProvider.AZURE_OPENAI
    client.return_value.chat.completions.create.return_value = response([])
    with patch(
        "co_op_translator.config.vision_config.config.check_azure_ai_vision"
    ) as legacy:
        warning = Mock()
        assert VisionConfig.validate_connectivity(on_warning=warning) is True
        warning.assert_not_called()
        legacy.assert_not_called()
    client.return_value.chat.completions.create.assert_called_once()
    monkeypatch.setattr(AzureOpenAIConfig, "get_active_env_set", lambda: None)
    assert VisionConfig.get_available_provider() is None
    with pytest.raises(ValueError, match="AZURE_OPENAI_CHAT_DEPLOYMENT_NAME"):
        ImageTranslator.create()


@pytest.mark.parametrize("use_async", [False, True])
def test_single_request_with_pixel_boxes(client, tmp_path, use_async):
    source = tmp_path / "text.webp"
    Image.new("RGB", (201, 101), "white").save(source)
    create = client.return_value.chat.completions.create
    create.return_value = response(
        [["Name", "이름", 100, 100, 700, 300], ["GitHub", "GitHub", 0, 0, 1000, 1000]]
    )
    with patch(
        "co_op_translator.core.vision.image_translator.TextTranslator.create"
    ) as text:
        translator = ImageTranslator.create()
        assert isinstance(translator, vision.AzureOpenAIImageTranslator)
        with patch.object(translator, "render_translated_image") as render:
            if use_async:
                result = asyncio.run(
                    translator.translate_image_async(source, "ko", True, True)
                )
            else:
                result = translator.translate_image(source, "ko", True, True)
            assert result is render.return_value
            render.assert_called_once_with(
                source,
                [{"text": "Name", "bounding_box": [18, 8, 142, 8, 142, 33, 18, 33]}],
                ["이름"],
                "ko",
                verbose=True,
                fast_mode=True,
            )
        text.return_value.translate_image_text.assert_not_called()
        text.return_value.translate_image_text_async.assert_not_called()
    assert (
        client.call_args.kwargs["base_url"]
        == "https://example.openai.azure.com/openai/v1"
    )
    create.assert_called_once()
    args = create.call_args.kwargs
    assert args["model"] == "my-deployment"
    assert "Korean" in args["messages"][0]["content"]
    url = args["messages"][1]["content"][0]["image_url"]["url"]
    assert url.startswith("data:image/png;base64,")
    with Image.open(BytesIO(base64.b64decode(url.split(",")[1]))) as submitted:
        assert submitted.size == (201, 101)


@pytest.mark.parametrize(
    "row",
    [
        ["x", "y"],
        ["x", "y", 0, 0, 100],
        ["x", "y", -1, 2, 3, 4],
        ["x", "y", 1, 2, 3, 1001],
        ["x", "y", True, 2, 3, 4],
        ["x", "y", "1", 2, 3, 4],
        ["x", "y", 0, 0, float("nan"), 4],
        ["x", "y", 0, 0, float("inf"), 4],
        ["x", "y", 500, 50, 200, 60],
        ["x", "y", 1, 0, 2, 100],
        ["x", "", 0, 0, 1000, 1000],
        [None, "y", 0, 0, 1000, 1000],
        ["x", "a\nb", 0, 0, 1000, 1000],
    ],
)
def test_one_invalid_region_rejects_entire_result(row):
    with pytest.raises(ValueError):
        vision._parse_regions(
            json.dumps({"lines": [["a", "b", 10, 10, 100, 100], row]}), 100, 100
        )


@pytest.mark.parametrize("invalid", [None, "{", "null", "{}", '{"lines":null}'])
def test_missing_lines_are_not_blank(invalid):
    with pytest.raises(ValueError):
        vision._parse_regions(invalid, 100, 100)


@pytest.mark.parametrize("lines", [[], [["12", "12", 0, 0, 1000, 1000]]])
def test_blank_or_unchanged_returns_original(client, tmp_path, lines):
    client.return_value.chat.completions.create.return_value = response(lines)
    path = tmp_path / "test.png"
    original = Image.new("RGBA", (200, 80), (21, 42, 63, 128))
    original.save(path)
    with patch("co_op_translator.core.vision.image_translator.TextTranslator.create"):
        assert (
            ImageTranslator.create().translate_image(path, "ko").tobytes()
            == original.tobytes()
        )


@pytest.mark.parametrize(
    "result",
    [
        response([], finish="length"),
        response([], refusal="no"),
        SimpleNamespace(choices=[]),
    ],
)
def test_truncation_and_refusal_fail(client, result):
    client.return_value.chat.completions.create.return_value = result
    with pytest.raises(ValueError):
        VisionConfig.validate_connectivity()


def test_only_failed_image_language_uses_ocr_and_saves_verified_output(
    client, tmp_path, monkeypatch
):
    monkeypatch.setenv("AZURE_AI_SERVICE_API_KEY", "ocr-key")
    monkeypatch.setenv("AZURE_AI_SERVICE_ENDPOINT", "https://ocr.example.com")
    source = tmp_path / "test.png"
    Image.new("RGB", (200, 100), "white").save(source)
    create = client.return_value.chat.completions.create
    create.side_effect = [
        response([["Heading", "Titre", 10, 10, 300, 100]]),
        response([["Before", "an\ninvalid line", 10, 10, 300, 100]]),
    ]
    boxes = [
        {"text": "Before", "bounding_box": [2, 2, 50, 2, 50, 11, 2, 11]},
        {"text": "12", "bounding_box": [2, 20, 22, 20, 22, 30, 2, 30]},
    ]
    rendered = Image.new("RGB", (200, 100), "blue")
    with (
        patch("co_op_translator.core.vision.image_translator.TextTranslator.create"),
        patch.object(vision, "DocumentIntelligenceImageTranslator") as ocr_factory,
    ):
        translator = ImageTranslator.create()
        ocr = ocr_factory.return_value
        ocr.extract_line_bounding_boxes.return_value = boxes
        text = ocr.text_translator.translate_image_text
        text.side_effect = [
            ImageTextResponseError("line count differs"),
            [" Antes\n ahora "],
            ["12"],
        ]
        ocr.render_translated_image.return_value = rendered
        project = ProjectImageTranslationMixin()
        project.root_dir = tmp_path
        project.image_dir = tmp_path / "translated_images"
        project.image_translator = translator

        fr = asyncio.run(project.translate_image(source, "fr"))
        ocr_factory.assert_not_called()
        es = asyncio.run(project.translate_image(source, "es"))
        assert asyncio.run(project.translate_image(source, "es")) == es

    ocr_factory.assert_called_once()
    ocr.extract_line_bounding_boxes.assert_called_once_with(source)
    assert text.call_args_list == [
        call(["Before", "12"], "es"),
        call(["Before"], "es"),
        call(["12"], "es"),
    ]
    ocr.render_translated_image.assert_called_once_with(
        source, [boxes[0]], ["Antes ahora"], "es", fast_mode=False, verbose=False
    )
    assert create.call_count == 2
    assert is_image_up_to_date(source, Path(fr))
    assert is_image_up_to_date(source, Path(es))


@pytest.mark.parametrize(
    "result", [response([], refusal="no"), response([], finish="content_filter")]
)
def test_refusal_never_uses_separate_ocr(client, tmp_path, monkeypatch, result):
    monkeypatch.setenv("AZURE_AI_SERVICE_API_KEY", "ocr-key")
    monkeypatch.setenv("AZURE_AI_SERVICE_ENDPOINT", "https://ocr.example.com")
    path = tmp_path / "test.png"
    Image.new("RGB", (200, 80), "white").save(path)
    client.return_value.chat.completions.create.return_value = result
    with (
        patch("co_op_translator.core.vision.image_translator.TextTranslator.create"),
        patch.object(vision, "DocumentIntelligenceImageTranslator") as ocr,
    ):
        with pytest.raises(ValueError, match="declined"):
            ImageTranslator.create().translate_image(path, "fr")
    ocr.assert_not_called()


def test_no_ocr_credentials_keeps_original_validation_error(
    client, tmp_path, monkeypatch
):
    monkeypatch.setattr(vision.AzureAIVisionConfig, "get_env_sets", lambda: [])
    path = tmp_path / "test.png"
    Image.new("RGB", (200, 80), "white").save(path)
    client.return_value.chat.completions.create.return_value = response(
        [["Before", "", 10, 10, 300, 100]]
    )
    with (
        patch("co_op_translator.core.vision.image_translator.TextTranslator.create"),
        patch.object(vision, "DocumentIntelligenceImageTranslator") as ocr,
    ):
        with pytest.raises(
            vision.ImageRegionResponseError, match="nonempty single-line"
        ):
            ImageTranslator.create().translate_image(path, "fr")
    ocr.assert_not_called()


def test_unusable_ocr_does_not_publish_an_image(client, tmp_path, monkeypatch):
    monkeypatch.setenv("AZURE_AI_SERVICE_API_KEY", "ocr-key")
    monkeypatch.setenv("AZURE_AI_SERVICE_ENDPOINT", "https://ocr.example.com")
    source = tmp_path / "test.png"
    Image.new("RGB", (200, 100), "white").save(source)
    client.return_value.chat.completions.create.return_value = response(
        [], finish="length"
    )
    with (
        patch("co_op_translator.core.vision.image_translator.TextTranslator.create"),
        patch.object(vision, "DocumentIntelligenceImageTranslator") as ocr,
    ):
        ocr.return_value.extract_line_bounding_boxes.return_value = []
        project = ProjectImageTranslationMixin()
        project.root_dir = tmp_path
        project.image_dir = tmp_path / "translated_images"
        project.image_translator = ImageTranslator.create()
        assert asyncio.run(project.translate_image(source, "fr")) == str(source)
    ocr.return_value.text_translator.translate_image_text.assert_not_called()
    assert not project._get_translated_image_path(source, "fr").exists()


def test_terra_default_is_independent_of_text_model_and_legacy_keys(
    client, monkeypatch
):
    monkeypatch.setenv("AZURE_OPENAI_MODEL_NAME", "gpt-4o")
    monkeypatch.setenv("AZURE_AI_SERVICE_API_KEY", "legacy")
    monkeypatch.setenv("AZURE_AI_SERVICE_ENDPOINT", "https://example.com")
    create = client.return_value.chat.completions.create
    create.return_value = response([])
    assert VisionConfig.validate_connectivity()
    assert create.call_args.kwargs["model"] == "gpt-6.1-terra"
    monkeypatch.setenv("AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME", "custom-terra")
    assert VisionConfig.validate_connectivity()
    assert create.call_args.kwargs["model"] == "custom-terra"
    assert AzureOpenAIConfig.get_chat_deployment_name() == "my-deployment"


def missing_deployment():
    return vision.NotFoundError(
        "DeploymentNotFound",
        response=httpx.Response(
            404, request=httpx.Request("POST", "https://example.com")
        ),
        body=None,
    )


def test_missing_terra_deployment_has_migration_hint(client):
    client.return_value.chat.completions.create.side_effect = missing_deployment()
    with pytest.raises(ValueError, match="AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME"):
        VisionConfig.validate_connectivity()


@pytest.mark.parametrize("missing", [True, False])
def test_numbered_fallback_uses_matching_deployment(
    client, config, monkeypatch, missing
):
    for key, value in config.items():
        monkeypatch.setenv(key + "_1", value)
    monkeypatch.setenv("AZURE_OPENAI_CHAT_DEPLOYMENT_NAME_1", "backup")
    monkeypatch.setenv(
        "AZURE_OPENAI_ENDPOINT_1", "https://backup.openai.azure.com/openai/v1/"
    )
    monkeypatch.setenv("AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME_1", "backup-terra")
    error = RuntimeError("rate limited")
    error.status_code = 429
    create = client.return_value.chat.completions.create
    create.side_effect = [missing_deployment() if missing else error, response([])]
    assert VisionConfig.validate_connectivity()
    assert [call.kwargs["model"] for call in create.call_args_list] == [
        "my-deployment",
        "backup-terra",
    ]
    assert (
        client.call_args.kwargs["base_url"]
        == "https://backup.openai.azure.com/openai/v1"
    )


@pytest.mark.parametrize("obstacle", [True, False])
def test_wrapped_line_only_expands_over_empty_pixels(obstacle):
    image = Image.new("RGB", (200, 100), "white")
    if obstacle:
        image.putpixel((120, 40), (0, 0, 0))
    boxes = [
        {"bounding_box": [10, 10, 180, 10, 180, 30, 10, 30]},
        {"bounding_box": [11, 32, 60, 32, 60, 50, 11, 50]},
    ]
    vision._fit_wrapped_lines(image, boxes)
    assert boxes[1]["bounding_box"][2::2][:2] == ([60, 60] if obstacle else [180, 180])


def test_invalid_image_never_renders_partial_output(client, tmp_path):
    source = tmp_path / "bad.png"
    Image.new("RGB", (200, 80), "white").save(source)
    client.return_value.chat.completions.create.return_value = response(
        [["Name", "이름", 0, 0, 600, 300], ["Text", "글자", 990, 500, 1, 800]]
    )
    with patch("co_op_translator.core.vision.image_translator.TextTranslator.create"):
        translator = ImageTranslator.create()
    with patch.object(translator, "render_translated_image") as render:
        with pytest.raises(ValueError, match="reversed"):
            asyncio.run(translator.translate_image_async(source, "ko"))
        render.assert_not_called()
    assert list(tmp_path.iterdir()) == [source]
