from types import SimpleNamespace as NS
from io import BytesIO
from unittest.mock import Mock, patch

import pytest
from PIL import Image

from co_op_translator.config.vision_config.config import VisionConfig
from co_op_translator.config.vision_config.provider import VisionProvider
from co_op_translator.core.vision.image_translator import ImageTranslator
from co_op_translator.core.vision.providers.azure.document_intelligence import (
    DocumentIntelligenceImageTranslator,
    _analyze_image,
    _extract_lines,
)
from co_op_translator.utils.vision.image_utils import image_png_bytes


def page(text="first", unit="pixel"):
    return NS(
        unit=unit,
        lines=[
            NS(
                content=text,
                polygon=[1.2, 2.1, 80.9, 2, 81, 20.2, 1, 20],
                spans=[NS(offset=0, length=10)],
            )
        ],
        words=[
            NS(confidence=0.99, span=NS(offset=0, length=5)),
            NS(confidence=0.55, span=NS(offset=6, length=4)),
            NS(confidence=0.01, span=NS(offset=20, length=3)),
        ],
    )


def test_document_read_keeps_all_pages_and_low_confidence_words():
    boxes = _extract_lines(NS(pages=[page(), page("second")]))
    assert [box["text"] for box in boxes] == ["first", "second"]
    assert boxes[0]["bounding_box"] == [1, 2, 81, 2, 81, 20, 1, 20]
    assert boxes[0]["confidence"] == 0.55


@pytest.mark.parametrize("unit", ["inch", None])
def test_document_read_rejects_non_pixel_coordinates(unit):
    with pytest.raises(ValueError, match="pixels"):
        _extract_lines(NS(pages=[page(unit=unit)]))


@pytest.mark.parametrize("polygon", [[1, 2], [float("nan")] * 8])
def test_document_read_rejects_invalid_polygons(polygon):
    sample = page()
    sample.lines[0].polygon = polygon
    with pytest.raises(ValueError, match="polygon"):
        _extract_lines(NS(pages=[sample]))


def test_blank_document_is_not_a_service_failure():
    assert _extract_lines(NS(pages=[NS(unit="pixel", lines=[], words=[])])) == []


def test_document_read_timeout_is_not_treated_as_blank():
    client = Mock()
    client.begin_analyze_document.return_value.result.return_value = None
    with pytest.raises(TimeoutError):
        _analyze_image(client, b"png")


def test_service_error_is_not_treated_as_blank():
    client = Mock()
    client.begin_analyze_document.side_effect = RuntimeError("service unavailable")
    with pytest.raises(RuntimeError, match="unavailable"):
        _analyze_image(client, b"png")


@pytest.fixture
def document_env(monkeypatch):
    monkeypatch.setenv(
        "AZURE_AI_SERVICE_ENDPOINT", "https://test.cognitiveservices.azure.com"
    )
    monkeypatch.setenv("AZURE_AI_SERVICE_API_KEY", "test-key")
    monkeypatch.setenv(
        "CO_OP_TRANSLATOR_VISION_PROVIDER", "azure_document_intelligence"
    )


def test_document_provider_factory_and_service_check(document_env):
    assert (
        VisionConfig.get_available_provider()
        == VisionProvider.AZURE_DOCUMENT_INTELLIGENCE
    )
    with patch("co_op_translator.core.vision.image_translator.TextTranslator.create"):
        assert isinstance(ImageTranslator.create(), DocumentIntelligenceImageTranslator)
    with (
        patch(
            "co_op_translator.core.vision.providers.azure.document_intelligence.check_document_intelligence"
        ) as probe,
        patch(
            "co_op_translator.config.vision_config.config.check_azure_ai_vision"
        ) as legacy,
    ):
        warning = Mock()
        assert VisionConfig.validate_connectivity(on_warning=warning) is True
        warning.assert_not_called()
    probe.assert_called_once()
    legacy.assert_not_called()


def test_explicit_invalid_provider_is_rejected(monkeypatch):
    monkeypatch.setenv("CO_OP_TRANSLATOR_VISION_PROVIDER", "typo")
    with pytest.raises(ValueError, match="CO_OP_TRANSLATOR_VISION_PROVIDER"):
        VisionConfig.get_available_provider()


def test_document_provider_uses_numbered_credential_fallback(
    document_env, monkeypatch, tmp_path
):
    from azure.core.exceptions import HttpResponseError
    from co_op_translator.utils.common.env_set_utils import _preferred_env_set_index

    _preferred_env_set_index.pop("azure_ai_service", None)
    monkeypatch.setenv(
        "AZURE_AI_SERVICE_ENDPOINT_1", "https://backup.cognitiveservices.azure.com"
    )
    monkeypatch.setenv("AZURE_AI_SERVICE_API_KEY_1", "backup-key")
    image = tmp_path / "input.png"
    Image.new("RGB", (200, 80), "white").save(image)
    error = HttpResponseError("rate limit")
    error.status_code = 429
    with (
        patch("co_op_translator.core.vision.image_translator.TextTranslator.create"),
        patch(
            "co_op_translator.core.vision.providers.azure.document_intelligence._create_client"
        ) as create,
        patch(
            "co_op_translator.core.vision.providers.azure.document_intelligence._analyze_image",
            side_effect=[error, []],
        ),
    ):
        assert (
            DocumentIntelligenceImageTranslator().extract_line_bounding_boxes(image)
            == []
        )
    assert [call.args[1] for call in create.call_args_list] == [
        "test-key",
        "backup-key",
    ]
    _preferred_env_set_index.pop("azure_ai_service", None)


@pytest.mark.parametrize("extension", ["webp", "gif", "png", "jpg"])
def test_image_formats_keep_renderer_dimensions_and_use_supported_ocr_input(
    tmp_path, extension
):
    source = tmp_path / f"input.{extension}"
    Image.new("RGB", (200, 80), "white").save(source)
    with Image.open(BytesIO(image_png_bytes(source))) as submitted:
        assert submitted.format == "PNG"
        assert submitted.size == (200, 80)


def test_ocr_does_not_apply_exif_orientation_separately_from_renderer(tmp_path):
    source = tmp_path / "input.jpg"
    image = Image.new("RGB", (200, 80), "white")
    exif = image.getexif()
    exif[274] = 6
    image.save(source, exif=exif)
    with Image.open(BytesIO(image_png_bytes(source))) as submitted:
        assert submitted.size == (200, 80)
        assert submitted.getexif().get(274) is None
