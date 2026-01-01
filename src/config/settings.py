"""Configuration settings and LLM initialization."""
import os
from dataclasses import dataclass
from dotenv import load_dotenv
from langchain_openai import AzureChatOpenAI

load_dotenv()


@dataclass
class Settings:
    """Application settings loaded from environment variables."""

    azure_openai_api_key: str = ""
    azure_openai_endpoint: str = ""
    openai_api_version: str = ""
    azure_deployment: str = "gpt-5.2-chat"

    def __post_init__(self):
        self.azure_openai_api_key = os.getenv("AZURE_OPENAI_API_KEY", "")
        self.azure_openai_endpoint = os.getenv("AZURE_OPENAI_ENDPOINT", "")
        self.openai_api_version = os.getenv("OPENAI_API_VERSION", "")

        # Set environment variables for Azure OpenAI SDK
        if self.azure_openai_api_key:
            os.environ["AZURE_OPENAI_API_KEY"] = self.azure_openai_api_key
        if self.azure_openai_endpoint:
            os.environ["AZURE_OPENAI_ENDPOINT"] = self.azure_openai_endpoint
        if self.openai_api_version:
            os.environ["OPENAI_API_VERSION"] = self.openai_api_version


settings = Settings()


def get_llm() -> AzureChatOpenAI:
    """Create and return an Azure OpenAI LLM instance."""
    return AzureChatOpenAI(azure_deployment=settings.azure_deployment)
