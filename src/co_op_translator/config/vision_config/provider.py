"""
Defines providers for Vision-related services.
"""

from enum import Enum


class VisionProvider(Enum):
    """Available vision providers."""

    AZURE_OPENAI = "azure_openai"  # Default
    AZURE_DOCUMENT_INTELLIGENCE = "azure_document_intelligence"
    AZURE_COMPUTER_VISION = "azure_computer_vision"  # Deprecated

    @property
    def display_name(self) -> str:
        """Get a human-readable display name."""
        return self.value.replace("_", " ").title()

    @property
    def env_prefix(self) -> str:
        """Get the environment variable prefix for this provider."""
        return self.value.upper() + "_"
