"""
Text-to-Speech (TTS) module for Jervis AI Voice Assistant.
Utilizes the pyttsx3 library for offline voice generation.
"""

import sys
from typing import Optional
import pyttsx3


class TextToSpeechError(Exception):
    """Exception raised when speech synthesis operations fail."""
    pass


class TextToSpeech:
    """Handles converting text to spoken audio using pyttsx3."""

    def __init__(self) -> None:
        """
        Initializes the TextToSpeech engine safely.
        Configures speech rate and volume.
        """
        self._engine: Optional[pyttsx3.Engine] = None

        try:
            # Initialize pyttsx3 engine. On macOS, it defaults to the native 'nsss' driver.
            self._engine = pyttsx3.init()
            self._engine.setProperty("rate", 170)
            self._engine.setProperty("volume", 1.0)
        except Exception as error:
            # Prevent crashes if the audio system is unavailable or driver fails to load
            print(
                f"Warning: Speech engine could not be initialized ({error}). "
                "Text-to-Speech will be disabled.",
                file=sys.stderr
            )
            self._engine = None

    def speak(self, text: str) -> None:
        """
        Synthesizes the given text to spoken audio.
        Blocks until the speech is completed.

        Args:
            text: The string content to speak.
        """
        if not text or not text.strip():
            return

        if not self._engine:
            print(f"TTS Disabled (No Engine): {text}", file=sys.stderr)
            return

        try:
            self._engine.say(text)
            self._engine.runAndWait()
        except Exception as error:
            print(f"Error during speech synthesis: {error}", file=sys.stderr)

    def stop(self) -> None:
        """
        Stops the speech synthesis immediately.
        """
        if not self._engine:
            return

        try:
            self._engine.stop()
        except Exception as error:
            print(f"Error stopping speech engine: {error}", file=sys.stderr)
