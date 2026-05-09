"""
Text to ASCII art converter.
Converts text strings into ASCII art using various font styles.
"""

from typing import List, Optional

from ..fonts import get_font, list_fonts


class TextConverter:
    """Converts text to ASCII art using registered fonts."""

    def convert(self, text: str, font: str = "standard", spacing: int = 1) -> str:
        """
        Convert text to ASCII art using the specified font.

        Args:
            text: The text string to convert.
            font: Name of the font to use (e.g. 'standard', 'banner', 'slant').
            spacing: Number of blank columns between characters.

        Returns:
            Multi-line string of the ASCII art.

        Raises:
            ValueError: If the specified font is not found.
        """
        if not text:
            return ""

        font_obj = get_font(font)
        return font_obj.render_text(text, spacing=spacing)

    def convert_multiline(
        self, text: str, font: str = "standard", line_spacing: int = 0
    ) -> str:
        """
        Convert multi-line text to ASCII art.

        Args:
            text: Multi-line text string to convert.
            font: Name of the font to use.
            line_spacing: Number of blank lines between each line of text.

        Returns:
            Multi-line string of the ASCII art.

        Raises:
            ValueError: If the specified font is not found.
        """
        if not text:
            return ""

        lines = text.split("\n")
        art_lines = []

        for i, line in enumerate(lines):
            if line.strip():
                line_art = self.convert(line, font=font)
                art_lines.append(line_art)
            if i < len(lines) - 1 and line_spacing > 0:
                art_lines.append("\n" * line_spacing)

        return "\n".join(art_lines)

    def convert_with_border(
        self,
        text: str,
        font: str = "standard",
        border_style: str = "round",
        padding: int = 1,
    ) -> str:
        """
        Convert text to ASCII art with a decorative border.

        Args:
            text: The text string to convert.
            font: Name of the font to use.
            border_style: Border style ('round', 'square', 'double', 'star', 'dash').
            padding: Number of blank columns/rows inside the border.

        Returns:
            Multi-line string of bordered ASCII art.

        Raises:
            ValueError: If the font or border style is not found.
        """
        if not text:
            return ""

        art = self.convert(text, font=font)
        return self._add_border(art, border_style=border_style, padding=padding)

    @staticmethod
    def _add_border(
        art: str, border_style: str = "round", padding: int = 1
    ) -> str:
        """
        Add a decorative border around ASCII art.

        Args:
            art: The ASCII art to border.
            border_style: Style of border.
            padding: Padding inside the border.

        Returns:
            Bordered ASCII art as a string.

        Raises:
            ValueError: If border_style is not recognized.
        """
        borders = {
            "round": {"tl": ".", "tr": ".", "bl": "'", "br": "'", "h": "-", "v": "|"},
            "square": {"tl": "+", "tr": "+", "bl": "+", "br": "+", "h": "-", "v": "|"},
            "double": {"tl": "#", "tr": "#", "bl": "#", "br": "#", "h": "=", "v": "|"},
            "star": {"tl": "*", "tr": "*", "bl": "*", "br": "*", "h": "*", "v": "*"},
            "dash": {"tl": "+", "tr": "+", "bl": "+", "br": "+", "h": "-", "v": "|"},
        }

        if border_style not in borders:
            raise ValueError(
                f"Unknown border style '{border_style}'. "
                f"Available: {', '.join(borders.keys())}"
            )

        b = borders[border_style]
        lines = art.split("\n")

        if not lines:
            return ""

        # Calculate content width
        content_width = max(len(line) for line in lines) if lines else 0
        inner_width = content_width + padding * 2

        # Build top and bottom borders
        top_border = f"{b['tl']}{b['h'] * inner_width}{b['tr']}"
        bottom_border = f"{b['bl']}{b['h'] * inner_width}{b['br']}"

        # Build content lines with padding and side borders
        result_lines = [top_border]

        # Add top padding
        for _ in range(padding):
            result_lines.append(f"{b['v']}{' ' * inner_width}{b['v']}")

        # Add content lines
        for line in lines:
            padded_line = " " * padding + line.ljust(content_width) + " " * padding
            result_lines.append(f"{b['v']}{padded_line}{b['v']}")

        # Add bottom padding
        for _ in range(padding):
            result_lines.append(f"{b['v']}{' ' * inner_width}{b['v']}")

        result_lines.append(bottom_border)

        return "\n".join(result_lines)
