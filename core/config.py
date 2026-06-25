"""
Configuration module for Jervis AI Voice Assistant.
Handles environment variable loading, validation, and immutability.
"""

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Self
from dotenv import load_dotenv


class ConfigurationError(ValueError):
    """Exception raised when configuration validation fails."""
    pass


@dataclass(frozen=True)
class Config:
    """Holds configuration settings for the application."""
    gemini_api_key: str
    app_name: str
    model_name: str
    project_root: Path

    @classmethod
    def load_from_env(cls) -> Self:
        """
        Loads the configuration from environment variables and .env file.
        
        Raises:
            ConfigurationError: If any required environment variable is missing or invalid.
        """
        project_root = Path(__file__).resolve().parent.parent
        dotenv_path = project_root / ".env"

        # Load environment variables from .env file if it exists
        if dotenv_path.exists():
            load_dotenv(dotenv_path=dotenv_path)
        else:
            # Fallback to system environment variables
            load_dotenv()

        # Retrieve and validate the Gemini API key
        gemini_api_key = os.environ.get("GEMINI_API_KEY")
        if not gemini_api_key or not gemini_api_key.strip():
            raise ConfigurationError(
                "GEMINI_API_KEY is not set or is empty in the environment / .env file. "
                "Please configure a valid Gemini API key to proceed."
            )

        # Retrieve app configuration with sensible defaults
        app_name = os.environ.get("APP_NAME", "Jervis").strip()
        model_name = os.environ.get("MODEL_NAME", "gemini-2.5-flash").strip()

        return cls(
            gemini_api_key=gemini_api_key.strip(),
            app_name=app_name,
            model_name=model_name,
            project_root=project_root
        )


# Global settings instance loaded at startup. Fails fast if configuration is invalid.
settings = Config.load_from_env()
