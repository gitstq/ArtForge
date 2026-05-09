"""
SVG output renderer for ASCII art.
Generates SVG images with monospace font rendering.
"""

import html
import os
from typing import Optional


class SVGRenderer:
    """Renders ASCII art as SVG images."""

    # Approximate character dimensions for monospace font
    _CHAR_WIDTH_RATIO = 0.6  # width/height ratio for monospace chars

    def render(
        self,
        ascii_art: str,
        font_size: int = 12,
        color: str = "#00ff00",
        bg_color: str = "#1a1a2e",
    ) -> str:
        """
        Generate an SVG image containing the ASCII art.

        Args:
            ascii_art: The ASCII art text to render.
            font_size: Font size in pixels.
            color: Text color in CSS format.
            bg_color: Background color in CSS format.

        Returns:
            SVG content as a string.
        """
        if not ascii_art:
            return self._empty_svg(font_size, color, bg_color)

        lines = ascii_art.split("\n")
        max_line_length = max(len(line) for line in lines) if lines else 0

        # Calculate dimensions
        char_width = font_size * self._CHAR_WIDTH_RATIO
        line_height = font_size * 1.2
        padding = 20

        svg_width = int(max_line_length * char_width) + padding * 2
        svg_height = int(len(lines) * line_height) + padding * 2

        # Build text elements
        text_elements = []
        for i, line in enumerate(lines):
            y = padding + (i + 1) * line_height - (line_height - font_size) / 2
            escaped_line = html.escape(line)
            # Use xml:space="preserve" to keep whitespace
            if escaped_line:
                text_elements.append(
                    f'    <text x="{padding}" y="{y:.1f}" '
                    f'font-family="\'Courier New\', Courier, monospace" '
                    f'font-size="{font_size}" fill="{color}" '
                    f'xml:space="preserve">{escaped_line}</text>'
                )
            else:
                # Empty line - still need a text element for spacing
                text_elements.append(
                    f'    <text x="{padding}" y="{y:.1f}" '
                    f'font-family="\'Courier New\', Courier, monospace" '
                    f'font-size="{font_size}" fill="{color}" '
                    f'xml:space="preserve"> </text>'
                )

        text_content = "\n".join(text_elements)

        svg_content = f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{svg_width}" height="{svg_height}" viewBox="0 0 {svg_width} {svg_height}">
  <rect width="{svg_width}" height="{svg_height}" fill="{bg_color}" rx="8" ry="8"/>
{text_content}
</svg>"""
        return svg_content

    def export(
        self,
        ascii_art: str,
        filepath: str,
        font_size: int = 12,
        color: str = "#00ff00",
        bg_color: str = "#1a1a2e",
    ) -> None:
        """
        Write rendered SVG to a file.

        Args:
            ascii_art: The ASCII art text to render.
            filepath: Output file path.
            font_size: Font size in pixels.
            color: Text color.
            bg_color: Background color.
        """
        content = self.render(
            ascii_art,
            font_size=font_size,
            color=color,
            bg_color=bg_color,
        )
        dirpath = os.path.dirname(filepath)
        if dirpath:
            os.makedirs(dirpath, exist_ok=True)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

    def _empty_svg(self, font_size: int, color: str, bg_color: str) -> str:
        """Generate an empty SVG placeholder."""
        width = 200
        height = 100
        return (
            f'<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" '
            f'height="{height}" viewBox="0 0 {width} {height}">\n'
            f'  <rect width="{width}" height="{height}" fill="{bg_color}" '
            f'rx="8" ry="8"/>\n'
            f'</svg>'
        )
