"""
Brain module for Jervis AI Voice Assistant.
Handles interactions with the Google Gemini API using the official google-genai SDK.
"""

import time
from google import genai
from google.genai.errors import APIError
from core.config import settings


class BrainError(Exception):
    """Custom exception raised when brain operations fail."""
    pass


class Brain:
    """Responsible for AI communication using the Google Gemini SDK."""

    def __init__(self) -> None:
        """Initializes the Gemini client using project settings."""
        self._client = genai.Client(api_key=settings.gemini_api_key)
        
        # Primary model is from settings, fallback is gemini-2.0-flash
        primary = settings.model_name or "gemini-2.5-flash"
        self._models = [primary]
        if primary != "gemini-2.0-flash":
            self._models.append("gemini-2.0-flash")

    def generate_response(self, prompt: str) -> str:
        """
        Sends a text prompt to the Gemini model and returns the text response.
        Supports automatic retries for HTTP 429/503 and falling back to a secondary model.

        Args:
            prompt: The text prompt to send to the Gemini model.

        Returns:
            The text response from the model.

        Raises:
            BrainError: If the API call fails or prompt is invalid.
        """
        if not prompt or not prompt.strip():
            raise BrainError("Prompt cannot be empty.")

        backoffs = [1, 2, 4]  # Exponential backoff: 1s, 2s, 4s

        for model in self._models:
            for attempt in range(4):  # 1 initial attempt + 3 retries
                try:
                    response = self._client.models.generate_content(
                        model=model,
                        contents=prompt,
                    )
                    # Check for empty response
                    if not response.text:
                        raise BrainError("Received an empty response from Gemini.")
                    return response.text
                except APIError as e:
                    # Retry only for HTTP 429 and HTTP 503
                    if e.code in (429, 503) and attempt < 3:
                        time.sleep(backoffs[attempt])
                        continue
                    # Break to fallback model if non-retryable error or all retries fail
                    break
                except BrainError:
                    # Let BrainError (like empty response) propagate directly without retry/fallback
                    raise
                except Exception:
                    # Other exceptions (network, etc.) fall back immediately
                    break

        # If all retries/models fail, raise a friendly BrainError
        raise BrainError("Google AI is temporarily unavailable. Please try again in a few moments.")

