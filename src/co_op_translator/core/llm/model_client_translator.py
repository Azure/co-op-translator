import asyncio
import json
from functools import partial
import logging
import time
from pathlib import Path
from pydantic import ConfigDict, Field, ValidationError, create_model

from co_op_translator.config.llm_config.config import LLMConfig
from co_op_translator.config.llm_config.provider import LLMProvider
from co_op_translator.core.llm.markdown_models import MarkdownModelRun
from co_op_translator.core.llm.markdown_translator import (
    MarkdownTranslator,
    TranslationContentFilterError,
    TranslationIncompleteError,
)
from co_op_translator.core.llm.model_clients import (
    TranslationModelClient,
    create_translation_model_client,
)
from co_op_translator.core.llm.model_clients.protocol import (
    ModelResponse,
    StructuredTranslationModelClient,
)
from co_op_translator.core.llm.model_clients.factory import (
    create_azure_deployment_client,
)
from co_op_translator.utils.common.env_set_utils import run_with_env_set_fallback_async
from co_op_translator.utils.markdown.constants import SPLIT_DELIMITER

logger = logging.getLogger(__name__)


class ModelClientMarkdownTranslator(MarkdownTranslator):
    """Translate Markdown through the framework-neutral model client boundary."""

    def __init__(
        self,
        provider: LLMProvider | None = None,
        root_dir: Path | None = None,
        translations_dir: Path | None = None,
        image_dir: Path | None = None,
        lang_subdir: Path | None = None,
        model_client: TranslationModelClient | None = None,
        context: str | None = None,
        model_run: MarkdownModelRun | None = None,
    ):
        super().__init__(
            root_dir,
            translations_dir=translations_dir,
            image_dir=image_dir,
            lang_subdir=lang_subdir,
            context=context,
            model_run=model_run,
        )
        if model_run is not None:
            options = model_run.options
            model_client = create_azure_deployment_client(options.primary_deployment)
            recovery_client = create_azure_deployment_client(
                options.recovery_deployment, max_retries=0
            )
            self._recovery_prompt_runner = partial(
                self._run_prompt_once, model_client=recovery_client
            )
        if provider is None and model_client is None:
            raise ValueError("A provider or injected model client is required.")

        self.provider = provider
        self._provider_config = (
            LLMConfig.get_provider_config_type(provider)
            if provider is not None
            else None
        )
        self._model_client_injected = model_client is not None
        self.model_client = model_client or self._initialize_model_client()
        active = (
            None
            if self._model_client_injected or self._provider_config is None
            else self._provider_config.get_active_env_set()
        )
        self._env_set_index = active.index if active is not None else None

    def _initialize_model_client(self) -> TranslationModelClient:
        if self.provider is None:
            raise ValueError("An injected model client is required without a provider.")
        return create_translation_model_client(self.provider)

    async def _run_prompt_once(
        self,
        prompt: str,
        index: int | str,
        total: int,
        *,
        model_client: TranslationModelClient | None = None,
    ) -> str:
        if isinstance(index, str):
            logger.info("Running system prompt: %s", index)
        else:
            logger.info("Running translation prompt %s/%s", index, total)

        parts = prompt.split(SPLIT_DELIMITER, 1)
        if len(parts) != 2:
            raise ValueError(
                "Prompt did not contain expected system/user split "
                "(missing SPLIT_DELIMITER)."
            )
        system_text, user_text = parts[0].strip(), parts[1]

        start_time = time.time()
        client = self.model_client if model_client is None else model_client
        schema = None
        if self._model_run is not None and isinstance(
            client, StructuredTranslationModelClient
        ):
            try:
                payload = json.loads(user_text)
            except (ValueError, TypeError):
                payload = None
            if (
                isinstance(payload, dict)
                and isinstance(payload.get("layout"), str)
                and isinstance(payload.get("fragments"), dict)
                and payload["fragments"]
                and all(
                    isinstance(key, str) and key.isdecimal() and isinstance(value, str)
                    for key, value in payload["fragments"].items()
                )
            ):
                schema = create_model(
                    "MarkdownProseFragments",
                    __config__=ConfigDict(extra="forbid"),
                    **{key: (str, Field(min_length=1)) for key in payload["fragments"]},
                )
        if schema is None:
            response = await client.complete(system_text, user_text)
        else:
            try:
                structured = await client.complete_structured(
                    system_text, user_text, response_format=schema
                )
                response = ModelResponse(content=structured.model_dump_json())
            except (ValidationError, json.JSONDecodeError) as exc:
                # Only malformed model output is retriable. HTTP, configuration,
                # and provider refusals retain their existing terminal behavior.
                raise TranslationIncompleteError(
                    "Structured prose response did not match the requested fragment schema.",
                    protected_placeholder_mismatch=True,
                ) from exc
        try:
            self._raise_for_finish_reason(response.finish_reason, index, total)
        except TranslationContentFilterError as exc:
            # Keep only known categories, never the provider response or partial text.
            raw = getattr(response, "raw_response", None)
            completion = getattr(raw, "raw_representation", None)
            categories = set()
            choices = list(getattr(completion, "choices", ()) or ())
            for message in getattr(raw, "messages", ()) or ():
                choices.extend(
                    getattr(content, "raw_representation", None)
                    for content in getattr(message, "contents", ()) or ()
                )
            for choice in choices:
                results = getattr(choice, "content_filter_results", None)
                if isinstance(results, dict):
                    for name in (
                        "hate",
                        "sexual",
                        "violence",
                        "self_harm",
                        "protected_material_text",
                        "protected_material_code",
                    ):
                        detail = results.get(name)
                        if isinstance(detail, dict) and detail.get("filtered") is True:
                            categories.add(name)
            if categories:
                raise TranslationContentFilterError(
                    f"{exc} Filter categories: {', '.join(sorted(categories))}."
                ) from exc
            raise
        logger.info(
            "Prompt %s/%s completed in %s seconds",
            index,
            total,
            time.time() - start_time,
        )
        await asyncio.sleep(1)
        return response.content

    async def _run_prompt(
        self,
        prompt: str,
        index: int | str,
        total: int,
    ) -> str:
        config = self._provider_config
        if self._model_client_injected or config is None:
            return await self._run_prompt_once(prompt, index, total)

        env_sets = config.get_env_sets()
        if not env_sets:
            return await self._run_prompt_once(prompt, index, total)

        async def _call_once():
            return await self._run_prompt_once(prompt, index, total)

        def _on_env_set_change(env_set):
            if self._env_set_index != env_set.index:
                self.model_client = self._initialize_model_client()
                self._env_set_index = env_set.index

        provider_name = self.provider.display_name if self.provider else "model client"
        return await run_with_env_set_fallback_async(
            env_sets=env_sets,
            group=config._GROUP,
            op_name=f"{provider_name} prompt {index}/{total}",
            fn=_call_once,
            on_env_set_change=_on_env_set_change,
            call_on_env_set_change_for_first_attempt=True,
        )
