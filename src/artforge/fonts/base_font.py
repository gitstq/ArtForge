"""
Base Font - Abstract base class for ASCII art fonts.
"""
from abc import ABC, abstractmethod
from typing import Dict, List


class BaseFont(ABC):
    """Abstract base class for all ASCII art fonts."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Internal font name identifier."""
        ...

    @property
    @abstractmethod
    def display_name(self) -> str:
        """Human-readable font name."""
        ...

    @property
    @abstractmethod
    def char_height(self) -> int:
        """Height of each character in lines."""
        ...

    @property
    @abstractmethod
    def char_width(self) -> int:
        """Maximum width of each character in columns."""
        ...

    @abstractmethod
    def get_char(self, char: str) -> List[str]:
        """Get the ASCII art representation of a character.

        Args:
            char: A single character (letter or digit).

        Returns:
            A list of strings, each representing one row of the character art.
        """
        ...

    @abstractmethod
    def get_supported_chars(self) -> str:
        """Return a string of all supported characters."""
        ...

    def get_info(self) -> Dict:
        """Get metadata about this font."""
        return {
            "name": self.name,
            "display_name": self.display_name,
            "char_height": self.char_height,
            "char_width": self.char_width,
            "supported_chars_count": len(self.get_supported_chars()),
            "supported_chars": self.get_supported_chars(),
        }

    def render_text(self, text: str, spacing: int = 1) -> str:
        """Render a string of text as ASCII art.

        Args:
            text: The text to render.
            spacing: Number of blank columns between characters.

        Returns:
            A multi-line string of the rendered text.
        """
        if not text:
            return ""

        text = text.upper()
        lines = [""] * self.char_height
        spacer = " " * spacing

        for idx, char in enumerate(text):
            if char == " ":
                char_art = [" " * self.char_width] * self.char_height
            elif char in self.get_supported_chars():
                char_art = self.get_char(char)
            else:
                char_art = ["?" * self.char_width] * self.char_height

            for i in range(self.char_height):
                if idx > 0:
                    lines[i] += spacer
                lines[i] += char_art[i]

        return "\n".join(lines)
