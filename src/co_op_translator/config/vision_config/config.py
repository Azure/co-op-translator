from dataclasses import dataclass
from typing import Callable, Dict, Optional
import logging
import os
from co_op_translator.config.llm_config.azure_openai import AzureOpenAIConfig
from co_op_translator.config.vision_config.provider import VisionProvider
from co_op_translator.config.vision_config.azure_computer_vision import (
    AzureAIVisionConfig,
)
from az_ai_healthcheck import check_azure_ai_vision
from co_op_translator.utils.common.env_set_utils import set_preferred_env_set

logger = logging.getLogger(__name__)


@dataclass
class VisionServiceConfig:
    """Configuration for a specific Vision service"""

    required: bool
    env_vars: Dict[str, Optional[str]]


class VisionConfig:
    """Configuration for Vision-related services."""

    @staticmethod
    def selected_provider() -> VisionProvider:
        value = os.getenv("CO_OP_TRANSLATOR_VISION_PROVIDER", "").strip()
        try:
            return VisionProvider(value or VisionProvider.AZURE_OPENAI.value)
        except ValueError as exc:
            raise ValueError(
                "Unsupported CO_OP_TRANSLATOR_VISION_PROVIDER: "
                f"{value!r}. Expected one of: "
                + ", ".join(item.value for item in VisionProvider)
            ) from exc

    @classmethod
    def get_available_provider(cls) -> Optional[VisionProvider]:
        """
        Check environment variables and return the available Vision provider.

        Returns:
            Optional[VisionProvider]: The available provider to use, or None if no provider is configured
        """
        provider = cls.selected_provider()
        config = cls.get_service_config(provider)
        if config and all(
            value and value.strip() for value in config.env_vars.values()
        ):
            return provider
        return None

    @classmethod
    def get_service_config(
        cls, provider: VisionProvider
    ) -> Optional[VisionServiceConfig]:
        """
        Get configuration for a specific Vision service.

        Args:
            provider: Vision provider to get configuration for.

        Returns:
            Optional[VisionServiceConfig]: Service configuration if available, None if not configured
        """
        if provider == VisionProvider.AZURE_OPENAI:
            active = AzureOpenAIConfig.get_active_env_set()
            if active is None:
                return None
            return VisionServiceConfig(required=True, env_vars=active.values.copy())
        if provider in (
            VisionProvider.AZURE_COMPUTER_VISION,
            VisionProvider.AZURE_DOCUMENT_INTELLIGENCE,
        ):
            azure_config = AzureAIVisionConfig()
            # If any required environment variable is missing, return None
            if not azure_config.get_api_key() or not azure_config.get_endpoint():
                return None

            return VisionServiceConfig(
                required=True,
                env_vars={
                    "AZURE_AI_SERVICE_API_KEY": azure_config.get_api_key(),
                    "AZURE_AI_SERVICE_ENDPOINT": azure_config.get_endpoint(),
                },
            )
        return None

    @staticmethod
    def missing_credentials_message() -> str:
        if VisionConfig.selected_provider() == VisionProvider.AZURE_OPENAI:
            return (
                "Image translation defaults to GPT-6.1 Terra. Configure AZURE_OPENAI_* "
                "including AZURE_OPENAI_CHAT_DEPLOYMENT_NAME and, for a custom Terra "
                "deployment, AZURE_OPENAI_IMAGE_DEPLOYMENT_NAME. For separate OCR set "
                "CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence "
                "and configure AZURE_AI_SERVICE_API_KEY and AZURE_AI_SERVICE_ENDPOINT."
            )
        return (
            "Image translation is not configured. Set AZURE_AI_SERVICE_API_KEY "
            "and AZURE_AI_SERVICE_ENDPOINT."
        )

    @staticmethod
    def check_configuration() -> bool:
        """
        Check if Azure AI Service is available and properly configured.

        Returns:
            bool: True if Azure AI Service is available and configured, False otherwise
        """
        return VisionConfig.get_available_provider() is not None

    @staticmethod
    def validate_connectivity(
        *, on_warning: Callable[[str], None] | None = None
    ) -> bool:
        """
        Validate the selected vision provider using a small in-memory image.
        """
        provider = VisionConfig.get_available_provider()
        if provider is None:
            return

        if provider == VisionProvider.AZURE_OPENAI:
            from co_op_translator.core.vision.providers.azure.azure_openai import (
                check_azure_openai_image,
            )

            check_azure_openai_image()
            return True

        if provider == VisionProvider.AZURE_COMPUTER_VISION and on_warning is not None:
            on_warning(
                "Azure Vision Image Analysis 4.0 (azure_computer_vision) is deprecated "
                "and will retire on September 25, 2028. Switch to the default Azure OpenAI provider or configure "
                "Document Intelligence Read and set "
                "CO_OP_TRANSLATOR_VISION_PROVIDER=azure_document_intelligence. "
                "See https://azure.github.io/co-op-translator/azure-ai-setup/"
            )

        env_sets = AzureAIVisionConfig.get_env_sets()
        if not env_sets:
            raise ValueError(
                "Azure AI Service configuration missing required values. Ensure AZURE_AI_SERVICE_ENDPOINT and AZURE_AI_SERVICE_API_KEY are set."
            )

        last_message: Optional[str] = None
        for env_set in env_sets:
            endpoint = env_set.values.get("AZURE_AI_SERVICE_ENDPOINT")
            api_key = env_set.values.get("AZURE_AI_SERVICE_API_KEY")
            if not endpoint or not api_key:
                continue

            try:
                if provider == VisionProvider.AZURE_DOCUMENT_INTELLIGENCE:
                    from co_op_translator.core.vision.providers.azure.document_intelligence import (
                        check_document_intelligence,
                    )

                    check_document_intelligence(endpoint, api_key)
                    set_preferred_env_set(AzureAIVisionConfig._GROUP, env_set.index)
                    return True
                else:
                    res = check_azure_ai_vision(
                        endpoint=endpoint,
                        api_key=api_key,
                        timeout=10.0,
                    )
            except Exception as e:
                last_message = str(e)
                continue

            if res.ok:
                set_preferred_env_set(AzureAIVisionConfig._GROUP, env_set.index)
                return True
            last_message = res.message

        raise ValueError(last_message or "Azure AI Vision connectivity check failed")
