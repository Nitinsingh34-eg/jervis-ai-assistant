"""
Assistant coordinator module for Jervis.
Orchestrates AI interaction (Brain) and persistence (MemoryManager).
"""

import sys
from typing import List
from core.brain import Brain, BrainError
from memory.memory_manager import MemoryManager, ConversationEntry


class AssistantError(Exception):
    """Custom exception raised when assistant operations fail."""
    pass


class JervisAssistant:
    """Coordinating assistant class that manages memory and brain interactions."""

    def __init__(self, brain: Brain | None = None, memory_manager: MemoryManager | None = None) -> None:
        """
        Initializes JervisAssistant with a Brain and MemoryManager.

        Args:
            brain: Optional Brain instance. Creates a new one if not provided.
            memory_manager: Optional MemoryManager instance. Creates a new one if not provided.
        """
        self._brain = brain or Brain()
        self._memory_manager = memory_manager or MemoryManager()

    def chat(self, user_message: str) -> str:
        """
        Processes a user message, fetches a response from Gemini using recent
        conversation history as context, and saves the conversation.

        Args:
            user_message: The message typed by the user.

        Returns:
            The assistant's generated response.

        Raises:
            AssistantError: If the chat operation fails due to Brain/AI errors.
        """
        # 1. Validate the user message
        if not user_message or not user_message.strip():
            raise AssistantError("User message cannot be empty.")

        cleaned_message = user_message.strip()

        # 2. Load recent conversation history gracefully (never crash on memory errors)
        history: List[ConversationEntry] = []
        try:
            history = self._memory_manager.load_history()
        except Exception as error:
            # Log warning to stderr but do not crash the chat flow
            print(f"Warning: Failed to load conversation history: {error}", file=sys.stderr)

        # 3. Build conversation context using the last 10 exchanges (up to 20 messages)
        recent_history = history[-10:]
        context_parts: List[str] = []
        for entry in recent_history:
            context_parts.append(f"User: {entry['user']}")
            context_parts.append(f"Assistant: {entry['assistant']}")

        context_parts.append(f"User: {cleaned_message}")
        prompt = "\n".join(context_parts)

        # 4. Send the context + current message to Brain.generate_response()
        try:
            assistant_response = self._brain.generate_response(prompt)
        except BrainError as error:
            # Propagate Brain errors wrapped in AssistantError
            raise AssistantError(f"Assistant brain error: {error}") from error
        except Exception as error:
            raise AssistantError(f"Unexpected error communicating with brain: {error}") from error

        # 5. Save the new conversation exchange to memory gracefully (never crash on memory errors)
        try:
            self._memory_manager.save(cleaned_message, assistant_response)
        except Exception as error:
            # Log warning to stderr but do not crash the chat flow
            print(f"Warning: Failed to save conversation history: {error}", file=sys.stderr)

        # 6. Return the assistant response
        return assistant_response
