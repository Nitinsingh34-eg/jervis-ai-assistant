"""
System controller module for Jervis.
Handles execution of macOS system commands (e.g. opening applications) using subprocess.
"""

import sys
import subprocess
import logging
from typing import Dict

# Set up logging for warning and error reporting
logger = logging.getLogger(__name__)


class SystemController:
    """Manages execution of system-level commands, currently supporting macOS."""

    def __init__(self) -> None:
        """Initializes the SystemController with supported command-to-app mappings."""
        self._command_map: Dict[str, str] = {
            "open chrome": "Google Chrome",
            "open safari": "Safari",
            "open vscode": "Visual Studio Code",
            "open terminal": "Terminal",
            "open finder": "Finder",
            "open calculator": "Calculator",
        }

    def execute(self, command: str) -> bool:
        """
        Executes a supported system command on macOS.

        Args:
            command: The command string to execute (e.g., 'open chrome').

        Returns:
            True if the command was successfully executed, False otherwise.
        """
        if not command or not isinstance(command, str):
            return False

        # Normalize command input
        normalized_command = command.strip().lower()

        # Check if command is supported
        if normalized_command not in self._command_map:
            logger.warning("Command '%s' is not supported.", command)
            return False

        # OS check (macOS support only)
        if sys.platform != "darwin":
            logger.error("System command execution is only supported on macOS (current platform: %s).", sys.platform)
            return False

        app_name = self._command_map[normalized_command]
        try:
            # Execute open command to launch the application
            subprocess.run(
                ["open", "-a", app_name],
                check=True,
                capture_output=True,
                text=True
            )
            return True
        except (subprocess.SubprocessError, FileNotFoundError) as e:
            logger.error("Failed to execute command '%s' (app: %s): %s", command, app_name, e)
            return False
        except Exception as e:
            logger.error("An unexpected error occurred while executing command '%s': %s", command, e)
            return False
