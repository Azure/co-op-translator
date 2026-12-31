import json
import re
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import AsyncMock, Mock

import pytest
from markdown_it import MarkdownIt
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
from co_op_translator.utils.markdown import (
    replace_markdown_link_destinations,
    restore_markdown_link_destinations,
)
from co_op_translator.utils.markdown.recovery import MarkdownProseSlots


def test_rejects_heading_shift_into_numbered_code_examples():
    translator = model_client_translator.ModelClientMarkdownTranslator(
        model_client=Mock()
    )
    source = (
        "### Application Debugging\n\n"
        "1. **Structured Logging:**\n@@CODE_BLOCK_0@@\n\n"
        "2. **Health Check Endpoints:**\n@@CODE_BLOCK_1@@\n\n"
        "## Common Error Codes\n"
    )
    shifted = (
        "### 。\n\n"
        "1. **アプリケーションのデバッグ:**\n@@CODE_BLOCK_0@@\n\n"
        "2. **構造化ログ:**\n@@CODE_BLOCK_1@@\n\n"
        "## ヘルスチェックエンドポイント\n"
    )
    with pytest.raises(TranslationIncompleteError) as caught:
        translator._validate_protected_placeholders(
            source, shifted, Path("ai-troubleshooting.md"), "1", 1
        )
    assert caught.value.protected_placeholder_mismatch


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


def _translate_fragments(
    user_content: str, translations: dict[str, str]
) -> ModelResponse:
    fragments = json.loads(user_content)["fragments"]
    translated = {
        key: translations.get(value, value)
        for key, value in reversed(fragments.items())
    }
    return ModelResponse(json.dumps(translated, ensure_ascii=False), "stop")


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
    terra.complete.side_effect = lambda _system, user: _translate_fragments(
        user, {"Guide": "Guía"}
    )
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
    assert "[Guía](https://example.com/guide)" in (
        tmp_path / "translations" / "es" / "guide.md"
    ).read_text(encoding="utf-8")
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
async def test_primary_retry_rebuilds_links_and_code_after_same_count_mismatch(clients):
    luna, terra, _ = clients
    source = (
        "| Lesson | Command |\n"
        "| --- | --- |\n"
        "| [Setup](./setup.md) | Run `make setup` |\n"
        "| [Test](./test.md) | Run `make test` |\n"
    )

    def move_placeholders(_system, user):
        placeholders = re.findall(r"@@(?:LINK_DESTINATION|INLINE_CODE)_\d+@@", user)
        assert len(placeholders) == 4
        return ModelResponse(
            re.sub(
                r"@@(?:LINK_DESTINATION|INLINE_CODE)_\d+@@",
                lambda _, replacements=iter(reversed(placeholders)): next(replacements),
                user,
            ),
            "stop",
        )

    def translate_retry(_system, user):
        payload = json.loads(user)
        assert (
            "| [{{3}}](@@LINK_DESTINATION_0@@) | {{4}} @@INLINE_CODE_0@@ |"
            in payload["layout"]
        )
        return _translate_fragments(
            user,
            {
                "Lesson": "Lección",
                "Command": "Comando",
                "Setup": "Configurar",
                "Test": "Probar",
                "Run": "Ejecuta CI/CD #1 (soporte_local)!",
            },
        )

    async def complete(system, user):
        translate = (
            move_placeholders if luna.complete.await_count == 1 else translate_retry
        )
        return translate(system, user)

    luna.complete.side_effect = complete
    translator = model_client_translator.ModelClientMarkdownTranslator(
        model_run=MarkdownModelRun(MarkdownModelOptions("luna-pilot", "terra-pilot"))
    )
    assert await translator.translate_markdown(source, "es") == (
        "| Lección | Comando |\n"
        "| --- | --- |\n"
        "| [Configurar](./setup.md) | Ejecuta CI/CD #1 (soporte_local)! `make setup` |\n"
        "| [Probar](./test.md) | Ejecuta CI/CD #1 (soporte_local)! `make test` |\n"
    )
    assert luna.complete.await_count == 2
    terra.complete.assert_not_awaited()


@pytest.mark.asyncio
@pytest.mark.parametrize("routed", [False, True])
async def test_inline_code_order_is_preserved_for_routed_markdown(routed, clients):
    luna, terra, _ = clients
    source = (
        "Run `first()` before `second()`.\n\nSee [help](https://example.com/help).\n"
    )
    model_run = (
        MarkdownModelRun(MarkdownModelOptions("luna-pilot", "terra-pilot"))
        if routed
        else None
    )
    translator = model_client_translator.ModelClientMarkdownTranslator(
        model_client=luna, model_run=model_run
    )

    def complete(_system, user):
        if user.startswith("{"):
            return _translate_fragments(
                user,
                {
                    "Run": "Ejecuta",
                    "before": "antes de",
                    "See": "Consulta",
                    "help": "ayuda",
                },
            )
        return ModelResponse(
            re.sub(
                r"@@INLINE_CODE_([01])@@",
                lambda marker: f"@@INLINE_CODE_{1 - int(marker[1])}@@",
                user,
            ),
            "stop",
        )

    luna.complete.side_effect = complete
    translated = await translator.translate_markdown(source, "es")
    if routed:
        assert translated == (
            "Ejecuta `first()` antes de `second()`.\n\n"
            "Consulta [ayuda](https://example.com/help).\n"
        )
        assert luna.complete.await_count == 2
    else:
        assert translated == (
            "Run `second()` before `first()`.\n\nSee [help](https://example.com/help).\n"
        )
        assert luna.complete.await_count == 1
    terra.complete.assert_not_awaited()


@pytest.mark.asyncio
async def test_routed_primary_retry_rejects_new_code_in_plain_markdown(clients):
    luna, terra, _ = clients
    translator = model_client_translator.ModelClientMarkdownTranslator(
        model_run=MarkdownModelRun(MarkdownModelOptions("luna-pilot", "terra-pilot"))
    )

    def complete(_system, user):
        if user.startswith("{"):
            return _translate_fragments(user, {"Follow the guide.": "Sigue la guía."})
        return ModelResponse(user.replace("the guide", "the `guide`"), "stop")

    luna.complete.side_effect = complete
    assert await translator.translate_markdown("Follow the guide.\n", "es") == (
        "Sigue la guía.\n"
    )
    assert luna.complete.await_count == 2
    terra.complete.assert_not_awaited()


def test_prose_recovery_preserves_parsed_links_and_reference_labels():
    source = (
        'See [Manual](manual.md "Open the guide"), [Guide], [Reference][], '
        "[Visible][Guide], ![Cover][], and https://example.com/docs.\n\n"
        "[Guide]: guide.md\n"
        '[Reference]: reference.md "Reference title"\n'
        "[Cover]: cover.png\n"
    )
    masked, destinations = replace_markdown_link_destinations(source)
    slots = MarkdownProseSlots.from_source(masked)
    assert "Open the guide" not in " ".join(slots.fragments.values())
    assert "Reference title" not in " ".join(slots.fragments.values())
    translated = {"See": "Consulta", "Manual": "Manual de uso", "Visible": "Guía"}
    rendered = slots.render(
        json.dumps(
            {
                key: translated.get(fragment, fragment)
                for key, fragment in slots.fragments.items()
            }
        )
    )
    rendered = restore_markdown_link_destinations(rendered, destinations)

    def parsed_links(text):
        return [
            (child.type, child.attrs)
            for block in MarkdownIt().parse(text)
            for child in (block.children or ())
            if child.type in {"link_open", "image"}
        ]

    assert parsed_links(rendered) == parsed_links(source)
    assert '[Manual de uso](manual.md "Open the guide")' in rendered
    assert "[Guide], [Reference][], [Guía][Guide], ![Cover][]" in rendered
    assert "https://example.com/docs" in rendered


@pytest.mark.parametrize(
    ("fragment", "error"),
    [
        ("Una <b>guía</b>", "fragment 1 contained reserved Markdown"),
        ("Una\nguía", "fragment 1 contained a line break"),
    ],
)
def test_prose_recovery_rejects_formatting_and_multiline_fragments(fragment, error):
    slots = MarkdownProseSlots.from_source("[Guide](@@LINK_DESTINATION_0@@)\n")
    with pytest.raises(ValueError, match=error):
        slots.render(json.dumps({"1": fragment}))


def test_prose_recovery_retains_emphasis_boundaries_for_korean_prose():
    source = (
        "This file is _gitignore-d_, keeping secrets safe.\n\n"
        "**Use your own account**. Then configure HUGGING_FACE_API_KEY and OpenAI.\n\n"
        "The service returns **base64 (@@INLINE_CODE_0@@)**, not a URL.\n"
    )
    slots = MarkdownProseSlots.from_source(source)
    replacements = {
        "This file is": "이 파일은",
        "keeping secrets safe.": "비밀을 안전하게 보호합니다.",
        "Use your own account": "본인 계정을 사용하세요",
        "Then configure": "그런 다음",
        "and OpenAI.": "및 OpenAI를 설정합니다.",
        "The service returns": "서비스가 반환하는 값은",
        "not a URL.": "URL이 아닙니다.",
    }
    assert "HUGGING_FACE_API_KEY" in slots.layout
    assert not any(key in slots.fragments.values() for key in ("API", "KEY", "HUGGING"))
    response = {
        key: replacements.get(fragment, fragment)
        for key, fragment in slots.fragments.items()
    }
    rendered = slots.render(json.dumps(response, ensure_ascii=False))
    assert rendered == (
        "이 파일은 _gitignore-d_, 비밀을 안전하게 보호합니다.\n\n"
        "**본인 계정을 사용하세요**. 그런 다음 HUGGING_FACE_API_KEY 및 OpenAI를 설정합니다.\n\n"
        "서비스가 반환하는 값은 **base64 (@@INLINE_CODE_0@@)**, URL이 아닙니다.\n"
    )


def test_prose_recovery_escapes_only_after_markup_would_change():
    slots = MarkdownProseSlots.from_source(
        "See [Guide](@@LINK_DESTINATION_0@@) and run @@INLINE_CODE_0@@.\n"
    )
    assert slots.render('{"1":"Consulta","2":"Guía","3":"y ejecuta"}') == (
        "Consulta [Guía](@@LINK_DESTINATION_0@@) y ejecuta @@INLINE_CODE_0@@.\n"
    )
    result = slots.render('{"1":"Consulta","2":"**Guía**","3":"y ejecuta"}')
    assert result == (
        "Consulta [&#42;&#42;Guía&#42;&#42;](@@LINK_DESTINATION_0@@) "
        "y ejecuta @@INLINE_CODE_0@@.\n"
    )
    inline = MarkdownIt().parse(result)[1].children
    assert [token.type for token in inline] == [
        "text",
        "link_open",
        "text",
        "link_close",
        "text",
    ]
    assert inline[2].content == "**Guía**"


@pytest.mark.parametrize(
    "prefix, suffix",
    [
        ("", "\nTranslation complete."),
        ("```json\n", "\n```\nTranslation complete."),
    ],
)
def test_prose_recovery_reads_single_complete_json_object(prefix, suffix):
    slots = MarkdownProseSlots.from_source("[Guide](@@LINK_DESTINATION_0@@)\n")
    assert slots.render(prefix + '{"1":"Guía"}' + suffix) == (
        "[Guía](@@LINK_DESTINATION_0@@)\n"
    )


@pytest.mark.parametrize(
    "response, error",
    [
        ('{"1":"Guía"}\n{"1":"Manual"}', "ambiguous extra JSON"),
        ('{"1":"Guía"}\n[{"1":"Manual"}]', "ambiguous extra JSON"),
        ('{"1":"Guía","1":"Manual"}', "Duplicate prose fragment ID"),
        ('{"2":"Manual"}\nTranslation complete.', "did not preserve all"),
    ],
)
def test_prose_recovery_rejects_ambiguous_or_unexpected_json(response, error):
    slots = MarkdownProseSlots.from_source("[Guide](@@LINK_DESTINATION_0@@)\n")
    with pytest.raises(ValueError, match=error):
        slots.render(response)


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


@pytest.mark.asyncio
async def test_recovery_uses_agent_framework_structured_output(clients):
    from co_op_translator.core.llm.model_clients.agent_framework import (
        AgentFrameworkModelClient,
    )

    async def respond(messages, *, options):
        schema = options["response_format"]
        return SimpleNamespace(value=schema.model_validate({"1": "デバッグ"}))

    client = AgentFrameworkModelClient(SimpleNamespace(get_response=respond))
    translator = model_client_translator.ModelClientMarkdownTranslator(
        model_run=MarkdownModelRun(MarkdownModelOptions("luna-pilot", "terra-pilot"))
    )
    payload = {"layout": "### {{1}}", "fragments": {"1": "Debugging"}}
    prompt = "Translate" + model_client_translator.SPLIT_DELIMITER + json.dumps(payload)
    result = await translator._run_prompt_once(prompt, 1, 1, model_client=client)
    assert json.loads(result) == {"1": "デバッグ"}
