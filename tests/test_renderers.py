"""Tests for ArtForge renderers."""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from artforge.renderers.color import ColorRenderer
from artforge.renderers.html import HTMLRenderer
from artforge.renderers.svg import SVGRenderer


class TestColorRenderer(unittest.TestCase):
    """Test cases for ColorRenderer."""

    def setUp(self):
        # Force enable colors for testing
        self.renderer = ColorRenderer(auto_disable=False)

    def test_named_color_render(self):
        """Test rendering with a named color."""
        result = self.renderer.render("hello", color="red")
        self.assertIn("hello", result)
        self.assertIn("\033[", result)

    def test_default_color_render(self):
        """Test rendering with default color."""
        result = self.renderer.render("hello", color="default")
        self.assertIn("hello", result)

    def test_hex_color_render(self):
        """Test rendering with a hex color."""
        result = self.renderer.render("hello", color="#ff0000")
        self.assertIn("hello", result)
        self.assertIn("\033[", result)

    def test_strip_ansi(self):
        """Test stripping ANSI codes."""
        colored = self.renderer.render("hello", color="red")
        stripped = ColorRenderer.strip_ansi(colored)
        self.assertEqual(stripped, "hello")

    def test_strip_ansi_plain_text(self):
        """Test stripping ANSI from plain text."""
        self.assertEqual(ColorRenderer.strip_ansi("hello"), "hello")

    def test_rainbow_render(self):
        """Test rainbow rendering."""
        result = self.renderer.render_rainbow("HELLO")
        self.assertIn("\033[", result)

    def test_rainbow_multiline(self):
        """Test rainbow rendering with multiple lines."""
        result = self.renderer.render_rainbow("AB\nCD")
        self.assertIn("\033[", result)

    def test_gradient_render(self):
        """Test gradient rendering."""
        result = self.renderer.render_gradient("HELLO", "#ff0000", "#0000ff")
        self.assertIn("\033[", result)

    def test_supported_colors(self):
        """Test getting supported colors."""
        colors = ColorRenderer.get_supported_colors()
        self.assertIn("red", colors)
        self.assertIn("green", colors)
        self.assertIn("cyan", colors)
        self.assertIn("bright_red", colors)

    def test_colors_disabled(self):
        """Test that colors are disabled when auto_disable is True."""
        renderer = ColorRenderer(auto_disable=True)
        # When not a TTY, colors should be disabled
        if not sys.stdout.isatty():
            result = renderer.render("hello", color="red")
            self.assertNotIn("\033[", result)

    def test_empty_text(self):
        """Test rendering empty text."""
        result = self.renderer.render("", color="red")
        self.assertEqual(result, "")


class TestHTMLRenderer(unittest.TestCase):
    """Test cases for HTMLRenderer."""

    def setUp(self):
        self.renderer = HTMLRenderer()
        self.sample_art = "  **  \n *  * \n  **  "

    def test_html_contains_doctype(self):
        """Test HTML output contains DOCTYPE."""
        result = self.renderer.render(self.sample_art)
        self.assertIn("<!DOCTYPE html>", result)

    def test_html_contains_pre(self):
        """Test HTML output contains pre tag."""
        result = self.renderer.render(self.sample_art)
        self.assertIn("<pre>", result)
        self.assertIn("</pre>", result)

    def test_html_contains_charset(self):
        """Test HTML output contains charset meta tag."""
        result = self.renderer.render(self.sample_art)
        self.assertIn("charset", result)

    def test_html_custom_color(self):
        """Test HTML output with custom color."""
        result = self.renderer.render(self.sample_art, color="#ff0000")
        self.assertIn("#ff0000", result)

    def test_html_custom_bg(self):
        """Test HTML output with custom background."""
        result = self.renderer.render(self.sample_art, bg_color="#000000")
        self.assertIn("#000000", result)

    def test_inline_render(self):
        """Test inline HTML rendering."""
        result = self.renderer.render_inline(self.sample_art)
        self.assertIn("<pre", result)
        self.assertNotIn("<!DOCTYPE", result)

    def test_export(self):
        """Test HTML export to file."""
        with tempfile.NamedTemporaryFile(suffix=".html", delete=False) as f:
            path = f.name
        try:
            self.renderer.export(self.sample_art, path)
            with open(path, "r") as f:
                content = f.read()
            self.assertIn("<!DOCTYPE html>", content)
        finally:
            os.unlink(path)


class TestSVGRenderer(unittest.TestCase):
    """Test cases for SVGRenderer."""

    def setUp(self):
        self.renderer = SVGRenderer()
        self.sample_art = "  **  \n *  * \n  **  "

    def test_svg_contains_xml_tag(self):
        """Test SVG output contains XML declaration."""
        result = self.renderer.render(self.sample_art)
        self.assertIn("<?xml", result)

    def test_svg_contains_svg_tag(self):
        """Test SVG output contains svg tag."""
        result = self.renderer.render(self.sample_art)
        self.assertIn("<svg", result)
        self.assertIn("</svg>", result)

    def test_svg_contains_text(self):
        """Test SVG output contains text elements."""
        result = self.renderer.render(self.sample_art)
        self.assertIn("<text", result)

    def test_svg_custom_color(self):
        """Test SVG with custom color."""
        result = self.renderer.render(self.sample_art, color="#ff0000")
        self.assertIn("#ff0000", result)

    def test_svg_empty_art(self):
        """Test SVG with empty art."""
        result = self.renderer.render("")
        self.assertIn("<svg", result)

    def test_export(self):
        """Test SVG export to file."""
        with tempfile.NamedTemporaryFile(suffix=".svg", delete=False) as f:
            path = f.name
        try:
            self.renderer.export(self.sample_art, path)
            with open(path, "r") as f:
                content = f.read()
            self.assertIn("<svg", content)
        finally:
            os.unlink(path)


if __name__ == "__main__":
    unittest.main()
