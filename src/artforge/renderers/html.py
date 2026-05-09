"""
HTML output renderer for ASCII art.
Generates complete HTML pages with styled, terminal-like appearance.
"""

import html
from typing import Optional


class HTMLRenderer:
    """Renders ASCII art as HTML with terminal-like styling."""

    def render(
        self,
        ascii_art: str,
        title: str = "ASCII Art",
        font_name: str = "",
        color: str = "#00ff00",
        bg_color: str = "#1a1a2e",
    ) -> str:
        """
        Generate a complete HTML page with styled ASCII art.

        Args:
            ascii_art: The ASCII art text to render.
            title: HTML page title.
            font_name: Custom monospace font name (empty for default).
            color: Text color in CSS format (default: green).
            bg_color: Background color in CSS format (default: dark blue).

        Returns:
            Complete HTML page as a string.
        """
        escaped_art = html.escape(ascii_art)
        font_family = f"'{font_name}', " if font_name else ""
        font_family += "'Courier New', Courier, monospace"

        html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{html.escape(title)}</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        body {{
            background-color: {bg_color};
            color: {color};
            font-family: {font_family};
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            padding: 20px;
        }}
        .terminal {{
            background-color: rgba(0, 0, 0, 0.3);
            border-radius: 8px;
            padding: 20px;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.5);
            max-width: 100%;
            overflow-x: auto;
        }}
        .terminal-header {{
            display: flex;
            gap: 6px;
            margin-bottom: 12px;
            padding-bottom: 8px;
            border-bottom: 1px solid rgba(255, 255, 255, 0.1);
        }}
        .terminal-dot {{
            width: 12px;
            height: 12px;
            border-radius: 50%;
        }}
        .dot-red {{ background-color: #ff5f56; }}
        .dot-yellow {{ background-color: #ffbd2e; }}
        .dot-green {{ background-color: #27c93f; }}
        pre {{
            font-family: {font_family};
            font-size: 14px;
            line-height: 1.3;
            white-space: pre;
            overflow-x: auto;
            margin: 0;
        }}
        @media (max-width: 768px) {{
            body {{
                padding: 10px;
            }}
            .terminal {{
                padding: 12px;
            }}
            pre {{
                font-size: 10px;
            }}
        }}
    </style>
</head>
<body>
    <div class="terminal">
        <div class="terminal-header">
            <div class="terminal-dot dot-red"></div>
            <div class="terminal-dot dot-yellow"></div>
            <div class="terminal-dot dot-green"></div>
        </div>
        <pre>{escaped_art}</pre>
    </div>
</body>
</html>"""
        return html_content

    def render_inline(
        self,
        ascii_art: str,
        color: str = "#00ff00",
    ) -> str:
        """
        Generate an inline HTML snippet for embedding ASCII art.

        Args:
            ascii_art: The ASCII art text to render.
            color: Text color in CSS format.

        Returns:
            Inline HTML snippet as a string.
        """
        escaped_art = html.escape(ascii_art)
        return (
            f'<pre style="color:{color};font-family:\'Courier New\',Courier,monospace;'
            f'line-height:1.3;white-space:pre;overflow-x:auto;">'
            f"{escaped_art}</pre>"
        )

    def export(
        self,
        ascii_art: str,
        filepath: str,
        title: str = "ASCII Art",
        font_name: str = "",
        color: str = "#00ff00",
        bg_color: str = "#1a1a2e",
    ) -> None:
        """
        Write rendered HTML to a file.

        Args:
            ascii_art: The ASCII art text to render.
            filepath: Output file path.
            title: HTML page title.
            font_name: Custom monospace font name.
            color: Text color.
            bg_color: Background color.
        """
        content = self.render(
            ascii_art,
            title=title,
            font_name=font_name,
            color=color,
            bg_color=bg_color,
        )
        # Ensure directory exists
        import os
        dirpath = os.path.dirname(filepath)
        if dirpath:
            os.makedirs(dirpath, exist_ok=True)

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)
