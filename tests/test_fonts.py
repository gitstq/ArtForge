"""Tests for ArtForge font system."""

import os
import sys
import unittest

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from artforge.fonts import list_fonts, get_font, FontRegistry


class TestFonts(unittest.TestCase):
    """Test cases for the font system."""

    def test_all_fonts_can_be_loaded(self):
        """Test all 9 fonts can be loaded via list_fonts."""
        fonts = list_fonts()
        self.assertEqual(len(fonts), 9)

    def test_font_names(self):
        """Test that all expected font names are present."""
        fonts = list_fonts()
        font_names = {f["name"] for f in fonts}
        expected = {"standard", "banner", "slant", "block", "shadow", "speed", "star", "mini", "bubble"}
        self.assertEqual(font_names, expected)

    def test_all_fonts_render_hello(self):
        """Test all fonts render 'HELLO' without errors."""
        fonts = list_fonts()
        for font_info in fonts:
            font_obj = get_font(font_info["name"])
            result = font_obj.render_text("HELLO")
            self.assertIsInstance(result, str)
            self.assertTrue(len(result) > 0, f"Font {font_info['name']} produced empty output")

    def test_fonts_support_a_z(self):
        """Test all fonts support A-Z characters."""
        fonts = list_fonts()
        for font_info in fonts:
            font_obj = get_font(font_info["name"])
            supported = font_obj.get_supported_chars()
            for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
                self.assertIn(ch, supported, f"Font {font_info['name']} missing char '{ch}'")

    def test_fonts_support_0_9(self):
        """Test all fonts support 0-9 characters."""
        fonts = list_fonts()
        for font_info in fonts:
            font_obj = get_font(font_info["name"])
            supported = font_obj.get_supported_chars()
            for ch in "0123456789":
                self.assertIn(ch, supported, f"Font {font_info['name']} missing char '{ch}'")

    def test_font_registry_works(self):
        """Test FontRegistry can register and retrieve fonts."""
        registry = FontRegistry()
        fonts = registry.list_fonts()
        self.assertGreater(len(fonts), 0)

        # Get first font
        first_name = fonts[0]["name"]
        font_obj = registry.get(first_name)
        self.assertIsNotNone(font_obj)
        self.assertEqual(font_obj.name, first_name)

    def test_unknown_font_raises_error(self):
        """Test that requesting an unknown font raises ValueError."""
        with self.assertRaises(ValueError):
            get_font("nonexistent_font_xyz")

    def test_empty_string_returns_empty(self):
        """Test that converting an empty string returns empty."""
        font_obj = get_font("standard")
        result = font_obj.render_text("")
        self.assertEqual(result, "")

    def test_font_info(self):
        """Test that font info returns expected keys."""
        font_obj = get_font("standard")
        info = font_obj.get_info()
        self.assertIn("name", info)
        self.assertIn("display_name", info)
        self.assertIn("char_height", info)
        self.assertIn("char_width", info)
        self.assertGreater(info["char_height"], 0)
        self.assertGreater(info["char_width"], 0)


if __name__ == "__main__":
    unittest.main()
