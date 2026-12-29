from types import SimpleNamespace
from unittest.mock import AsyncMock

import pytest

from co_op_translator.api import run_translation, translation
from co_op_translator.core.project.project_translator import ProjectTranslator
from co_op_translator.config.base_config import Config
from co_op_translator.config.llm_config.config import LLMConfig
from co_op_translator.core.llm.markdown_translator import (
    MarkdownTranslator,
    TranslationContentFilterError,
)
from co_op_translator.core.llm.model_client_translator import (
    ModelClientMarkdownTranslator,
)
from co_op_translator.core.llm.model_clients.protocol import ModelResponse
from co_op_translator.utils.markdown.constants import SPLIT_DELIMITER


def test_retry_api_skips_unrelated_files_and_relocates_same_language(
    monkeypatch, tmp_path
):
    monkeypatch.setattr(translation, "ProjectTranslator", ProjectTranslator)
    monkeypatch.setattr(Config, "check_configuration", lambda: None)
    monkeypatch.setattr(LLMConfig, "validate_connectivity", lambda: None)
    fake = AsyncMock()
    monkeypatch.setattr(MarkdownTranslator, "create", lambda *args, **kwargs: fake)
    source = tmp_path / "guide.md"
    source.write_text("# Guide\n\n[Code](demo.py)\n")
    (tmp_path / "demo.py").write_text("pass")
    (tmp_path / "other.md").write_text("ignore")
    args = dict(
        root_dir=str(tmp_path),
        language_codes="en fr",
        markdown=True,
        source_language="en",
    )
    assert run_translation(**args, retry_pairs={(source, "en")}) == (1, 0)
    fake.translate_markdown.assert_not_awaited()
    output = tmp_path / "translations/en/guide.md"
    assert output.read_text() == "# Guide\n\n[Code](../../demo.py)\n"
    assert not (tmp_path / "translations/fr/guide.md").exists()
    assert not (tmp_path / "translations/en/other.md").exists()
    for invalid in [set(), {(tmp_path.parent / "outside.md", "en")}]:
        with pytest.raises(ValueError):
            run_translation(**args, retry_pairs=invalid)


@pytest.mark.asyncio
async def test_filter_categories_are_allowlisted_without_provider_text():
    choice = SimpleNamespace(
        content_filter_results={
            "hate": {"filtered": True},
            "violence": {"filtered": False},
            "private": {"filtered": True},
        }
    )
    raw = SimpleNamespace(
        messages=[
            SimpleNamespace(contents=[SimpleNamespace(raw_representation=choice)])
        ]
    )
    client = AsyncMock()
    client.complete.return_value = ModelResponse(
        "partial private text", "content_filter", raw
    )
    translator = ModelClientMarkdownTranslator(model_client=client)
    with pytest.raises(TranslationContentFilterError) as error:
        await translator._run_prompt_once("system" + SPLIT_DELIMITER + "message", 1, 1)
    assert "hate" in str(error.value)
    assert "private" not in str(error.value) and "violence" not in str(error.value)
