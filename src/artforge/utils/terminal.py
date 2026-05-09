"""
Terminal utility functions for ArtForge.
Provides terminal size detection, color support checks, and display helpers.
"""

import os
import shutil
import sys
from typing import Tuple


class Terminal:
    """Utility class for terminal-related operations."""

    @staticmethod
    def get_size() -> Tuple[int, int]:
        """
        Get the terminal width and height.

        Returns:
            Tuple of (width, height). Falls back to (80, 24) if
            the terminal size cannot be determined.
        """
        try:
            size = os.get_terminal_size()
            return (size.columns, size.lines)
        except (OSError, ValueError):
            # Fallback when not running in a terminal
            return (80, 24)

    @staticmethod
    def supports_color() -> bool:
        """
        Check if the terminal supports color output.

        Returns:
            True if color output is likely supported.
        """
        # Check if stdout is a terminal
        if not sys.stdout.isatty():
            return False

        # Check platform
        if sys.platform == "win32":
            return os.environ.get("ANSICON") is not None or "256color" in os.environ.get(
                "TERM", ""
            )

        # On Unix-like systems, check TERM
        term = os.environ.get("TERM", "")
        if term in ("dumb", ""):
            return False

        return True

    @staticmethod
    def clear() -> None:
        """Clear the terminal screen."""
        if sys.platform == "win32":
            os.system("cls")
        else:
            # ANSI escape sequence
            print("\033[2J\033[H", end="", flush=True)

    @staticmethod
    def center_text(text: str) -> str:
        """
        Center text within the terminal width.

        Args:
            text: The text to center.

        Returns:
            Centered text string.
        """
        width, _ = Terminal.get_size()
        lines = text.split("\n")
        centered_lines = []
        for line in lines:
            # Strip ANSI codes for width calculation
            clean_line = _strip_ansi(line)
            visible_len = len(clean_line)
            padding = max(0, (width - visible_len) // 2)
            centered_lines.append(" " * padding + line)
        return "\n".join(centered_lines)

    @staticmethod
    def print_banner(text: str, color: str = "cyan") -> None:
        """
        Print a styled banner with the given text.

        Args:
            text: Banner text.
            color: Named color for the banner text.
        """
        width, _ = Terminal.get_size()

        # Color codes
        color_codes = {
            "red": "\033[91m",
            "green": "\033[92m",
            "yellow": "\033[93m",
            "blue": "\033[94m",
            "magenta": "\033[95m",
            "cyan": "\033[96m",
            "white": "\033[97m",
        }
        reset = "\033[0m"
        bold = "\033[1m"
        c = color_codes.get(color, "")

        # Build banner
        banner_width = min(width - 4, max(len(text) + 4, 40))
        padding = (banner_width - len(text)) // 2

        print()
        print(f"{c}{bold}{'=' * banner_width}{reset}")
        print(f"{c}{bold}{' ' * padding}{text}{' ' * padding}{reset}")
        print(f"{c}{bold}{'=' * banner_width}{reset}")
        print()

    @staticmethod
    def progress_bar(current: int, total: int, width: int = 40) -> str:
        """
        Generate a progress bar string.

        Args:
            current: Current progress value.
            total: Total/maximum value.
            width: Width of the progress bar in characters.

        Returns:
            Progress bar string.
        """
        if total <= 0:
            return "[" + " " * width + "] 0%"

        ratio = min(current / total, 1.0)
        filled = int(width * ratio)
        empty = width - filled

        # Use block characters for a nicer look
        bar = "\u2588" * filled + "\u2591" * empty
        percent = int(ratio * 100)

        return f"[{bar}] {percent}%"


def _strip_ansi(text: str) -> str:
    """Remove ANSI escape codes from text."""
    import re
    return re.sub(r"\033\[[0-9;]*m", "", text)
