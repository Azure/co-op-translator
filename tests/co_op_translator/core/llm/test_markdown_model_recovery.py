import json
import re
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

import pytest
from httpx import AsyncClient, MockTransport, Response
from openai import AsyncOpenAI

from co_op_translator.api import MarkdownModelOptions, run_translation
from co_op_translator.config.llm_config.azure_openai import AzureOpenAIConfig
from co_op_translator.core.llm import model_client_translator
from co_op_translator.core.llm.markdown_models import MarkdownModelRun
from co_op_translator.core.llm.markdown_translator import (
    MarkdownRecoveryError,
    TranslationContentFilterError,
    TranslationIncompleteError,
)
from co_op_translator.core.llm.model_clients import ModelResponse
from co_op_translator.core.llm.model_clients.factory import (
    create_azure_deployment_client,
)
from co_op_translator.core.project.translation import project_markdown_translation


@pytest.mark.asyncio
async def test_explicit_deployment_uses_pinned_resource_and_azure_v1(
    monkeypatch,
):
    def mock_endpoint(request):
        assert request.url.host == "primary.openai.azure.com"
        assert request.url.path == "/openai/v1/chat/completions"
        assert json.loads(request.content)["model"] == "terra-recovery"
        return Response(
            200,
            json={
                "id": "response",
                "object": "chat.completion",
                "created": 0,
                "model": "terra-recovery",
                "choices": [
                    {
                        "index": 0,
                        "message": {"role": "assistant", "content": "Translation"},
                        "finish_reason": "stop",
                    }
                ],
                "usage": {
                    "prompt_tokens": 1,
                    "completion_tokens": 1,
                    "total_tokens": 2,
                },
            },
        )

    monkeypatch.setattr(
        AzureOpenAIConfig,
        "get_env_sets",
        lambda: [
            SimpleNamespace(
                index=2,
                values={"AZURE_OPENAI_ENDPOINT": "https://preferred.openai.azure.com"},
            ),
            SimpleNamespace(
                index=0,
                values={
                    "AZURE_OPENAI_ENDPOINT": "https://primary.openai.azure.com/",
                    "AZURE_OPENAI_API_KEY": "test-key",
                },
            ),
        ],
    )
    async with AsyncClient(transport=MockTransport(mock_endpoint)) as http_client:

        def create_sdk_client(**kwargs):
            assert kwargs["max_retries"] == 0
            return AsyncOpenAI(**kwargs, http_client=http_client)

        monkeypatch.setattr("openai.AsyncOpenAI", create_sdk_client)
        client = create_azure_deployment_client("terra-recovery", max_retries=0)
        response = await client.complete("Rules", "Source")
    assert response.content == "Translation"
    assert response.finish_reason == "stop"


def _drop_destination(user_content: str) -> ModelResponse:
    unsafe = re.sub(r"@@LINK_DESTINATION_\d+@@", "wrong.md", user_content)
    return ModelResponse(unsafe, "stop")


def _complete(user_content: str) -> ModelResponse:
    return ModelResponse(user_content, "stop")


def _drop_suffix(user_content: str) -> ModelResponse:
    prefix, suffix = user_content.split("@@LINE_0002@@", 1)
    end = re.search(r"@@COOP_CHUNK_END:[^@]+@@", suffix)
    assert end is not None
    return ModelResponse(
        prefix.replace("First paragraph", "Primer párrafo") + end.group(0), "stop"
    )


@pytest.fixture
def clients(monkeypatch):
    luna = SimpleNamespace(complete=AsyncMock())
    terra = SimpleNamespace(complete=AsyncMock())
    instances = {"luna-pilot": luna, "terra-pilot": terra}
    created = []

    def create_client(deployment, *, max_retries=2):
        created.append((deployment, max_retries))
        return instances[deployment]

    monkeypatch.setattr(
        model_client_translator, "create_azure_deployment_client", create_client
    )
    monkeypatch.setattr(
        model_client_translator, "asyncio", SimpleNamespace(sleep=AsyncMock())
    )
    return luna, terra, created


def test_project_uses_configured_models_to_recover_a_broken_link(
    tmp_path, monkeypatch, clients
):
    from co_op_translator.api import translation

    luna, terra, created = clients
    luna.complete.side_effect = lambda _system, user: _drop_destination(user)
    terra.complete.side_effect = lambda _system, user: _complete(user)
    monkeypatch.setattr(translation.Config, "check_configuration", lambda: True)
    health_check = Mock()
    monkeypatch.setattr(translation.LLMConfig, "validate_connectivity", health_check)
    (tmp_path / "guide.md").write_text("[Guide](https://example.com/guide)\n")
    events = []

    assert run_translation(
        "es",
        root_dir=str(tmp_path),
        markdown=True,
        markdown_models=MarkdownModelOptions("luna-pilot", "terra-pilot"),
        progress_callback=events.append,
    ) == (1, 0)
    assert (
        "https://example.com/guide"
        in (tmp_path / "translations" / "es" / "guide.md").read_text()
    )
    assert created == [("luna-pilot", 2), ("terra-pilot", 0)]
    assert luna.complete.await_count == 2
    assert terra.complete.await_count == 1
    health_check.assert_not_called()
    recovery = [
        event
        for event in events
        if event.type == "block_retry" and event.metadata.get("route") == "recovery"
    ]
    assert len(recovery) == 1
    assert recovery[0].metadata["deployment"] == "terra-pilot"
    assert recovery[0].metadata["reason"] == "protected_placeholder_mismatch"


@pytest.mark.asyncio
async def test_recovery_sends_only_the_untranslated_suffix(clients):
    luna, terra, _ = clients
    luna.complete.side_effect = lambda _system, user: _drop_suffix(user)
    terra.complete.side_effect = lambda _system, user: ModelResponse(
        user.replace("Second paragraph", "Segundo párrafo"), "stop"
    )
    translator = model_client_translator.ModelClientMarkdownTranslator(
        model_run=MarkdownModelRun(MarkdownModelOptions("luna-pilot", "terra-pilot"))
    )

    result = await translator.translate_markdown(
        "First paragraph\nSecond paragraph\n", "es"
    )
    assert result == "Primer párrafo\nSegundo párrafo\n"
    assert luna.complete.await_count == 2
    args = terra.complete.await_args.args
    assert "First paragraph" not in args[1]
    assert "Second paragraph" in args[1]


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("finish_reason", "expected_error", "primary_calls"),
    [
        ("length", TranslationIncompleteError, 2),
        ("content_filter", TranslationContentFilterError, 1),
    ],
)
async def test_provider_failures_do_not_escalate(
    clients, finish_reason, expected_error, primary_calls
):
    luna, terra, _ = clients
    luna.complete.return_value = ModelResponse("", finish_reason)
    translator = model_client_translator.ModelClientMarkdownTranslator(
        model_run=MarkdownModelRun(MarkdownModelOptions("luna-pilot", "terra-pilot"))
    )

    with pytest.raises(expected_error):
        await translator.translate_markdown("One short line\n", "es")
    assert luna.complete.await_count == primary_calls
    terra.complete.assert_not_awaited()


@pytest.mark.asyncio
async def test_timeout_after_structural_failure_does_not_escalate(clients):
    luna, terra, _ = clients
    luna.complete.side_effect = [ModelResponse("", "stop"), TimeoutError()]
    translator = model_client_translator.ModelClientMarkdownTranslator(
        model_run=MarkdownModelRun(MarkdownModelOptions("luna-pilot", "terra-pilot"))
    )

    with pytest.raises(TranslationIncompleteError):
        await translator.translate_markdown("One short line\n", "es")
    assert luna.complete.await_count == 2
    terra.complete.assert_not_awaited()


@pytest.mark.asyncio
async def test_script_validation_failure_can_recover(clients):
    source = "This is a long English sentence to test script validation.\n"
    target = "ꯃꯤꯇꯩ ꯃꯌꯦꯛ ꯌꯦꯡꯁꯤꯟꯅꯕ ꯄꯥꯎꯇꯥꯛ ꯋꯥꯍꯩ ꯑꯃꯅꯤ꯫\n"
    luna, terra, _ = clients
    luna.complete.side_effect = lambda _system, user: _complete(user)
    terra.complete.side_effect = lambda _system, user: ModelResponse(
        user.replace(source.strip(), target.strip()), "stop"
    )
    translator = model_client_translator.ModelClientMarkdownTranslator(
        model_run=MarkdownModelRun(MarkdownModelOptions("luna-pilot", "terra-pilot"))
    )

    result = await translator._translate_chunk_with_recovery(
        source,
        "mni",
        "Manipuri (Meitei Mayek)",
        False,
        Path("guide.md"),
        "1",
        1,
        1,
        0,
        1,
    )
    assert result == target
    assert luna.complete.await_count == 2
    assert terra.complete.await_count == 1


@pytest.mark.asyncio
async def test_budget_spans_instances_and_recovery_output_must_pass_validation(clients):
    luna, terra, _ = clients
    luna.complete.side_effect = lambda _system, user: _drop_destination(user)
    terra.complete.side_effect = lambda _system, user: _drop_destination(user)
    run = MarkdownModelRun(MarkdownModelOptions("luna-pilot", "terra-pilot", 1))

    translator = model_client_translator.ModelClientMarkdownTranslator(model_run=run)
    with pytest.raises(MarkdownRecoveryError, match="Markdown recovery failed") as exc:
        await translator.translate_markdown(
            "[Guide](https://example.com/guide)\n", "es"
        )
    assert isinstance(exc.value.__cause__, TranslationIncompleteError)
    assert terra.complete.await_count == 1

    second_group = model_client_translator.ModelClientMarkdownTranslator(model_run=run)
    with pytest.raises(MarkdownRecoveryError, match="call limit reached"):
        await second_group.translate_markdown(
            "[Guide](https://example.com/guide)\n", "es"
        )
    assert luna.complete.await_count == 4
    assert terra.complete.await_count == 1


@pytest.mark.asyncio
async def test_incremental_recovery_failure_propagates(tmp_path, monkeypatch):
    mixin = project_markdown_translation.ProjectMarkdownTranslationMixin()
    mixin.translation_state_provider = SimpleNamespace(load_baseline=Mock())
    target = tmp_path / "translated.md"
    target.write_text("Existing reviewed translation\n")
    failure = MarkdownRecoveryError("Test recovery failure")
    build_markdown = AsyncMock(side_effect=failure)
    monkeypatch.setattr(
        project_markdown_translation, "build_incremental_markdown", build_markdown
    )

    with pytest.raises(MarkdownRecoveryError) as exc_info:
        await mixin._try_incremental_markdown(
            "Source\n", tmp_path / "guide.md", target, "es"
        )
    assert exc_info.value is failure
    assert target.read_text() == "Existing reviewed translation\n"
