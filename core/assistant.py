"""
Assistant coordinator module for Jervis.
Orchestrates AI interaction (Brain), persistence (MemoryManager), voice (TextToSpeech), and system commands (SystemController).
"""

import sys
from typing import List
from core.brain import Brain, BrainError
from memory.memory_manager import MemoryManager, ConversationEntry
from voice.tts import TextToSpeech
from modules.system import SystemController


class AssistantError(Exception):
    """Custom exception raised when assistant operations fail."""
    pass


class JervisAssistant:
    """Coordinating assistant class that manages memory, brain, speech, and system interactions."""

    def __init__(
        self,
        brain: Brain | None = None,
        memory_manager: MemoryManager | None = None,
        tts: TextToSpeech | None = None,
        system: SystemController | None = None
    ) -> None:
        """
        Initializes JervisAssistant with a Brain, MemoryManager, TextToSpeech, and SystemController.

        Args:
            brain: Optional Brain instance. Creates a new one if not provided.
            memory_manager: Optional MemoryManager instance. Creates a new one if not provided.
            tts: Optional TextToSpeech instance. Creates a new one if not provided.
            system: Optional SystemController instance. Creates a new one if not provided.
        """
        self._brain = brain or Brain()
        self._memory_manager = memory_manager or MemoryManager()
        self._tts = tts or TextToSpeech()
        self._system = system or SystemController()

    def chat(self, user_message: str) -> str:
        """
        Processes a user message. First intercepts system commands. If matched, executes
        the command and speaks/returns "Done.". Otherwise, queries the Gemini brain.

        Args:
            user_message: The message typed by the user.

        Returns:
            The assistant's response.

        Raises:
            AssistantError: If the chat operation fails due to Brain/AI errors.
        """
        # 1. Validate the user message
        if not user_message or not user_message.strip():
            raise AssistantError("User message cannot be empty.")

        cleaned_message = user_message.strip()

        # 2. Intercept and execute system commands
        try:
            if self._system.execute(cleaned_message):
                # Speak "Done."
                try:
                    self._tts.speak("Done.")
                except Exception as error:
                    print(f"Warning: Failed to speak response: {error}", file=sys.stderr)
                # Return "Done."
                return "Done."
        except Exception as error:
            print(f"Warning: System execution encountered an error: {error}", file=sys.stderr)

        # 3. Load recent conversation history gracefully (never crash on memory errors)
        history: List[ConversationEntry] = []
        try:
            history = self._memory_manager.load_history()
        except Exception as error:
            # Log warning to stderr but do not crash the chat flow
            print(f"Warning: Failed to load conversation history: {error}", file=sys.stderr)

        # 4. Build conversation context using the last 10 exchanges (up to 20 messages)
        recent_history = history[-10:]
        context_parts: List[str] = []
        for entry in recent_history:
            context_parts.append(f"User: {entry['user']}")
            context_parts.append(f"Assistant: {entry['assistant']}")

        context_parts.append(f"User: {cleaned_message}")
        prompt = "\n".join(context_parts)

        # 5. Send the context + current message to Brain.generate_response()
        try:
            assistant_response = self._brain.generate_response(prompt)
        except BrainError as error:
            # Propagate Brain errors wrapped in AssistantError
            raise AssistantError(f"Assistant brain error: {error}") from error
        except Exception as error:
            raise AssistantError(f"Unexpected error communicating with brain: {error}") from error

        # 6. Save the new conversation exchange to memory gracefully (never crash on memory errors)
        try:
            self._memory_manager.save(cleaned_message, assistant_response)
        except Exception as error:
            # Log warning to stderr but do not crash the chat flow
            print(f"Warning: Failed to save conversation history: {error}", file=sys.stderr)

        # 7. Speak the response (never crash the assistant on voice/speech errors)
        try:
            self._tts.speak(assistant_response)
        except Exception as error:
            # Log warning but return response text normally
            print(f"Warning: Failed to speak response: {error}", file=sys.stderr)

        # 8. Return the assistant response
        return assistant_response

