"""
ANSI color renderer for terminal ASCII art output.
Supports named colors, hex colors, rainbow gradients, and true color (24-bit).
"""

import os
import re
import sys
from typing import List, Optional, Tuple


class ColorRenderer:
    """Renders ASCII art with ANSI color codes for terminal output."""

    # Named color mappings to ANSI codes
    NAMED_COLORS = {
        "default": "\033[39m",
        "black": "\033[30m",
        "red": "\033[31m",
        "green": "\033[32m",
        "yellow": "\033[33m",
        "blue": "\033[34m",
        "magenta": "\033[35m",
        "cyan": "\033[36m",
        "white": "\033[37m",
        "bright_black": "\033[90m",
        "bright_red": "\033[91m",
        "bright_green": "\033[92m",
        "bright_yellow": "\033[93m",
        "bright_blue": "\033[94m",
        "bright_magenta": "\033[95m",
        "bright_cyan": "\033[96m",
        "bright_white": "\033[97m",
    }

    RESET = "\033[0m"

    # ANSI 256-color grayscale ramp (indices 232-255)
    _GRAYSCALE_RAMP = list(range(232, 256))

    # Rainbow colors for gradient
    _RAINBOW_COLORS = [
        (255, 0, 0),    # red
        (255, 127, 0),  # orange
        (255, 255, 0),  # yellow
        (0, 255, 0),    # green
        (0, 0, 255),    # blue
        (75, 0, 130),   # indigo
        (148, 0, 211),  # violet
    ]

    def __init__(self, auto_disable: bool = True):
        """
        Initialize ColorRenderer.

        Args:
            auto_disable: If True, automatically disable colors when
                          output is not a terminal.
        """
        self._colors_enabled = True
        if auto_disable and not sys.stdout.isatty():
            self._colors_enabled = False

    @property
    def colors_enabled(self) -> bool:
        """Whether color output is currently enabled."""
        return self._colors_enabled

    @colors_enabled.setter
    def colors_enabled(self, value: bool) -> None:
        """Enable or disable color output."""
        self._colors_enabled = value

    def render(self, text: str, color: str = "default") -> str:
        """
        Wrap text with ANSI color codes.

        Args:
            text: The text to colorize.
            color: Named color (e.g. 'red', 'bright_green') or hex color
                   (e.g. '#ff0000').

        Returns:
            Text wrapped with ANSI color codes, or plain text if colors
            are disabled.
        """
        if not self._colors_enabled or not text:
            return text

        if color in self.NAMED_COLORS:
            return f"{self.NAMED_COLORS[color]}{text}{self.RESET}"
        elif color.startswith("#"):
            ansi_code = self._hex_to_ansi(color)
            if ansi_code:
                return f"{ansi_code}{text}{self.RESET}"

        # Unknown color name, return plain text
        return text

    def render_rainbow(self, text: str) -> str:
        """
        Apply rainbow gradient to each line of text.

        Args:
            text: Multi-line text to apply rainbow coloring to.

        Returns:
            Rainbow-colored text, or plain text if colors are disabled.
        """
        if not self._colors_enabled or not text:
            return text

        lines = text.split("\n")
        result_lines = []

        for line in lines:
            # Strip ANSI codes for length calculation
            clean_line = self.strip_ansi(line)
            line_length = len(clean_line)

            if line_length == 0:
                result_lines.append(line)
                continue

            rainbow_line = []
            color_index = 0.0

            for char in line:
                # Skip ANSI escape sequences
                if char == "\033":
                    # Find the end of the escape sequence
                    idx = line.index(char)
                    end = line.find("m", idx)
                    if end != -1:
                        seq = line[idx:end + 1]
                        rainbow_line.append(seq)
                        # Advance past this sequence in the loop
                        # We handle this by tracking position differently
                        continue

                # Calculate rainbow color for this position
                t = color_index / max(line_length - 1, 1)
                r, g, b = self._interpolate_rainbow(t)
                ansi_code = self._rgb_to_ansi(r, g, b)
                rainbow_line.append(f"{ansi_code}{char}")
                color_index += 1

            result_lines.append("".join(rainbow_line) + self.RESET)

        return "\n".join(result_lines)

    def render_gradient(self, text: str, start_color: str, end_color: str) -> str:
        """
        Apply a gradient between two colors across the text.

        Args:
            text: Multi-line text to apply gradient to.
            start_color: Starting color (named or hex).
            end_color: Ending color (named or hex).

        Returns:
            Gradient-colored text, or plain text if colors are disabled.
        """
        if not self._colors_enabled or not text:
            return text

        start_rgb = self._parse_color(start_color)
        end_rgb = self._parse_color(end_color)

        if start_rgb is None or end_rgb is None:
            return text

        lines = text.split("\n")
        result_lines = []

        for line in lines:
            clean_line = self.strip_ansi(line)
            line_length = len(clean_line)

            if line_length == 0:
                result_lines.append(line)
                continue

            gradient_line = []
            pos = 0

            i = 0
            while i < len(line):
                char = line[i]
                if char == "\033":
                    # Copy ANSI escape sequence as-is
                    end = line.find("m", i)
                    if end != -1:
                        gradient_line.append(line[i:end + 1])
                        i = end + 1
                        continue

                t = pos / max(line_length - 1, 1)
                r = int(start_rgb[0] + (end_rgb[0] - start_rgb[0]) * t)
                g = int(start_rgb[1] + (end_rgb[1] - start_rgb[1]) * t)
                b = int(start_rgb[2] + (end_rgb[2] - start_rgb[2]) * t)
                ansi_code = self._rgb_to_ansi(r, g, b)
                gradient_line.append(f"{ansi_code}{char}")
                pos += 1
                i += 1

            result_lines.append("".join(gradient_line) + self.RESET)

        return "\n".join(result_lines)

    @staticmethod
    def strip_ansi(text: str) -> str:
        """
        Remove all ANSI escape codes from text.

        Args:
            text: Text containing ANSI codes.

        Returns:
            Plain text with all ANSI codes removed.
        """
        return re.sub(r"\033\[[0-9;]*m", "", text)

    @classmethod
    def get_supported_colors(cls) -> List[str]:
        """
        Return list of supported named colors.

        Returns:
            List of color names that can be used with render().
        """
        return list(cls.NAMED_COLORS.keys())

    @staticmethod
    def is_truecolor_supported() -> bool:
        """
        Check if the terminal supports true color (24-bit).

        Returns:
            True if true color is likely supported.
        """
        term = os.environ.get("TERM", "")
        colorterm = os.environ.get("COLORTERM", "")

        if "truecolor" in colorterm or "24bit" in colorterm:
            return True
        if "xterm-256color" in term:
            return True
        if "screen-256color" in term or "tmux-256color" in term:
            return True

        return False

    def _hex_to_ansi(self, hex_color: str) -> Optional[str]:
        """
        Convert a hex color string to an ANSI escape code.

        Args:
            hex_color: Hex color string (e.g. '#ff0000').

        Returns:
            ANSI escape code string, or None if invalid.
        """
        rgb = self._parse_hex(hex_color)
        if rgb is None:
            return None
        return self._rgb_to_ansi(*rgb)

    @staticmethod
    def _parse_hex(hex_color: str) -> Optional[Tuple[int, int, int]]:
        """
        Parse a hex color string to RGB tuple.

        Args:
            hex_color: Hex color string (e.g. '#ff0000' or 'ff0000').

        Returns:
            Tuple of (r, g, b) integers (0-255), or None if invalid.
        """
        hex_color = hex_color.lstrip("#")
        if len(hex_color) != 6:
            return None
        try:
            r = int(hex_color[0:2], 16)
            g = int(hex_color[2:4], 16)
            b = int(hex_color[4:6], 16)
            return (r, g, b)
        except ValueError:
            return None

    def _parse_color(self, color: str) -> Optional[Tuple[int, int, int]]:
        """
        Parse a color (named or hex) to RGB tuple.

        Args:
            color: Named color or hex color string.

        Returns:
            Tuple of (r, g, b), or None if unrecognized.
        """
        # Named color to RGB mapping
        _NAMED_RGB = {
            "black": (0, 0, 0),
            "red": (205, 0, 0),
            "green": (0, 205, 0),
            "yellow": (205, 205, 0),
            "blue": (0, 0, 238),
            "magenta": (205, 0, 205),
            "cyan": (0, 205, 205),
            "white": (229, 229, 229),
            "bright_red": (255, 0, 0),
            "bright_green": (0, 255, 0),
            "bright_yellow": (255, 255, 0),
            "bright_blue": (92, 92, 255),
            "bright_magenta": (255, 0, 255),
            "bright_cyan": (0, 255, 255),
            "bright_white": (255, 255, 255),
            "default": (229, 229, 229),
        }

        if color in _NAMED_RGB:
            return _NAMED_RGB[color]
        if color.startswith("#"):
            return self._parse_hex(color)
        return None

    @staticmethod
    def _rgb_to_ansi(r: int, g: int, b: int) -> str:
        """
        Convert RGB values to an ANSI escape code.
        Uses true color (24-bit) if supported, otherwise falls back to
        ANSI 256-color.

        Args:
            r: Red component (0-255).
            g: Green component (0-255).
            b: Blue component (0-255).

        Returns:
            ANSI escape code string.
        """
        if ColorRenderer.is_truecolor_supported():
            return f"\033[38;2;{r};{g};{b}m"
        else:
            # Convert to nearest ANSI 256-color
            index = ColorRenderer._rgb_to_256(r, g, b)
            return f"\033[38;5;{index}m"

    @staticmethod
    def _rgb_to_256(r: int, g: int, b: int) -> int:
        """
        Convert RGB to nearest ANSI 256-color index.

        Args:
            r: Red (0-255).
            g: Green (0-255).
            b: Blue (0-255).

        Returns:
            ANSI 256-color index (0-255).
        """
        # Check grayscale range
        if r == g == b:
            if r < 8:
                return 16
            if r > 248:
                return 231
            return 232 + round((r - 8) / 247 * 23)

        # Convert to 6x6x6 color cube
        r_idx = round(r / 255 * 5)
        g_idx = round(g / 255 * 5)
        b_idx = round(b / 255 * 5)
        return 16 + (36 * r_idx) + (6 * g_idx) + b_idx

    def _interpolate_rainbow(self, t: float) -> Tuple[int, int, int]:
        """
        Interpolate rainbow color at position t (0.0 to 1.0).

        Args:
            t: Position along the rainbow (0.0 = start, 1.0 = end).

        Returns:
            Tuple of (r, g, b) integers.
        """
        colors = self._RAINBOW_COLORS
        n = len(colors)

        if t <= 0.0:
            return colors[0]
        if t >= 1.0:
            return colors[-1]

        # Find the two colors to interpolate between
        segment = t * (n - 1)
        idx = int(segment)
        frac = segment - idx

        if idx >= n - 1:
            return colors[-1]

        c1 = colors[idx]
        c2 = colors[idx + 1]

        r = int(c1[0] + (c2[0] - c1[0]) * frac)
        g = int(c1[1] + (c2[1] - c1[1]) * frac)
        b = int(c1[2] + (c2[2] - c1[2]) * frac)

        return (r, g, b)
