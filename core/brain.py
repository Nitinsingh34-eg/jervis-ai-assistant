"""
Brain module for Jervis AI Voice Assistant.
Handles interactions with the Google Gemini API using the official google-genai SDK.
"""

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
        self._model = settings.model_name

    def generate_response(self, prompt: str) -> str:
        """
        Sends a text prompt to the Gemini model and returns the text response.

        Args:
            prompt: The text prompt to send to the Gemini model.

        Returns:
            The text response from the model.

        Raises:
            BrainError: If the API call fails or a network/validation error occurs.
        """
        if not prompt or not prompt.strip():
            raise BrainError("Prompt cannot be empty.")

        try:
            response = self._client.models.generate_content(
                model=self._model,
                contents=prompt,
            )
            # Ensure we received a valid text response
            if not response.text:
                raise BrainError("Received an empty response from Gemini.")
            return response.text
        except APIError as e:
            # Re-raise SDK APIError wrapped in BrainError
            raise BrainError(f"Gemini API error occurred: {e.message} (Status Code: {e.code})") from e
        except Exception as e:
            # Re-raise any other unexpected errors (e.g. connection timeout) wrapped in BrainError
            raise BrainError(f"An unexpected error occurred while communicating with Gemini: {e}") from e
