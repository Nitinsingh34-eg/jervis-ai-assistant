"""
Memory manager module for Jervis AI Voice Assistant.
Handles persistent conversation history storage using JSON.
"""

import json
from pathlib import Path
from typing import TypedDict, List


class ConversationEntry(TypedDict):
    """Schema for a single conversation exchange."""
    user: str
    assistant: str


class MemoryManager:
    """Manages reading, writing, and clearing of conversation history stored in JSON format."""

    def __init__(self, history_file_path: Path | None = None) -> None:
        """
        Initializes the MemoryManager.

        Args:
            history_file_path: Optional custom path to the history JSON file.
                               Defaults to 'memory/history.json'.
        """
        if history_file_path is None:
            self._file_path = Path(__file__).resolve().parent / "history.json"
        else:
            self._file_path = history_file_path

        self._ensure_history_exists()

    def _ensure_history_exists(self) -> None:
        """Creates the history file with an empty list if it does not exist."""
        if not self._file_path.exists():
            self._write_raw_history([])

    def _write_raw_history(self, history: List[ConversationEntry]) -> None:
        """Writes the conversation history to the JSON file."""
        try:
            self._file_path.parent.mkdir(parents=True, exist_ok=True)
            with open(self._file_path, "w", encoding="utf-8") as file:
                json.dump(history, file, indent=4, ensure_ascii=False)
        except IOError as error:
            # Propagate system I/O errors for upper layers to handle
            raise OSError(f"Could not write to history file at {self._file_path}: {error}") from error

    def load_history(self) -> List[ConversationEntry]:
        """
        Loads the conversation history from the JSON file.
        Handles corrupted JSON files gracefully by returning an empty list.

        Returns:
            A list of dictionary conversation entries.
        """
        if not self._file_path.exists():
            return []

        try:
            with open(self._file_path, "r", encoding="utf-8") as file:
                data = json.load(file)
                if isinstance(data, list):
                    return data
                return []
        except (json.JSONDecodeError, TypeError, ValueError, OSError):
            # Gracefully handle corrupted files or read failures
            return []

    def save(self, user_message: str, assistant_message: str) -> None:
        """
        Saves a new conversation entry to the history.
        Keeps only the last 20 conversation entries.

        Args:
            user_message: The prompt sent by the user.
            assistant_message: The response returned by the assistant.
        """
        history = self.load_history()

        entry: ConversationEntry = {
            "user": user_message,
            "assistant": assistant_message
        }
        history.append(entry)

        # Limit history to the last 20 entries
        if len(history) > 20:
            history = history[-20:]

        self._write_raw_history(history)

    def clear_history(self) -> None:
        """Clears all conversation history from the JSON file."""
        self._write_raw_history([])
