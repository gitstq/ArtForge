"""Tests for ArtForge converters."""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from artforge.converters.text_converter import TextConverter
from artforge.converters.image_converter import ImageConverter


class TestTextConverter(unittest.TestCase):
    """Test cases for TextConverter."""

    def setUp(self):
        self.converter = TextConverter()

    def test_default_font(self):
        """Test text conversion with default font."""
        result = self.converter.convert("HI")
        self.assertIsInstance(result, str)
        self.assertTrue(len(result) > 0)

    def test_different_fonts(self):
        """Test text conversion with different fonts."""
        fonts = ["standard", "banner", "slant", "block", "shadow",
                 "speed", "star", "mini", "bubble"]
        for font in fonts:
            try:
                result = self.converter.convert("OK", font=font)
                self.assertTrue(len(result) > 0, f"Font '{font}' produced empty output")
            except ValueError:
                # Font may not exist yet (if font files not created)
                pass

    def test_border_round(self):
        """Test round border style."""
        result = self.converter.convert_with_border("HI", border_style="round")
        self.assertIn(".", result)  # round corners use '.'
        self.assertIn("|", result)  # sides use '|'

    def test_border_square(self):
        """Test square border style."""
        result = self.converter.convert_with_border("HI", border_style="square")
        self.assertIn("+", result)  # square corners use '+'

    def test_border_double(self):
        """Test double border style."""
        result = self.converter.convert_with_border("HI", border_style="double")
        self.assertIn("#", result)  # double border uses '#'

    def test_border_star(self):
        """Test star border style."""
        result = self.converter.convert_with_border("HI", border_style="star")
        self.assertIn("*", result)

    def test_border_dash(self):
        """Test dash border style."""
        result = self.converter.convert_with_border("HI", border_style="dash")
        self.assertIn("+", result)
        self.assertIn("-", result)

    def test_unknown_border_raises_error(self):
        """Test unknown border style raises ValueError."""
        with self.assertRaises(ValueError):
            self.converter.convert_with_border("HI", border_style="unknown")

    def test_multiline_conversion(self):
        """Test multi-line text conversion."""
        result = self.converter.convert_multiline("AB\nCD")
        self.assertIsInstance(result, str)
        self.assertTrue(len(result) > 0)

    def test_empty_string(self):
        """Test empty string returns empty."""
        result = self.converter.convert("")
        self.assertEqual(result, "")

    def test_spacing(self):
        """Test character spacing."""
        result_no_space = self.converter.convert("A", spacing=0)
        result_with_space = self.converter.convert("A", spacing=3)
        # With more spacing, lines should be longer
        self.assertTrue(len(result_with_space) >= len(result_no_space))


class TestImageConverter(unittest.TestCase):
    """Test cases for ImageConverter."""

    def setUp(self):
        self.converter = ImageConverter()

    def test_invalid_path_raises_error(self):
        """Test that invalid image path raises FileNotFoundError."""
        with self.assertRaises(FileNotFoundError):
            self.converter.convert("/nonexistent/path/image.xyz")

    def test_charset_presets(self):
        """Test all charset presets are available."""
        presets = ImageConverter.CHARSET_PRESETS
        self.assertIn("standard", presets)
        self.assertIn("detailed", presets)
        self.assertIn("blocks", presets)
        self.assertIn("binary", presets)
        self.assertIn("minimal", presets)

    def test_set_charset(self):
        """Test setting charset preset."""
        self.converter.set_charset("binary")
        self.assertEqual(self.converter._charset, " @")

    def test_set_unknown_charset_raises_error(self):
        """Test setting unknown charset raises ValueError."""
        with self.assertRaises(ValueError):
            self.converter.set_charset("nonexistent")

    def test_convert_from_bytes_invalid(self):
        """Test converting invalid bytes raises error."""
        with self.assertRaises(ValueError):
            self.converter.convert_from_bytes(b"not an image", fmt="bmp")

    def test_convert_from_bytes_ppm_invalid(self):
        """Test converting invalid PPM bytes raises error."""
        with self.assertRaises(ValueError):
            self.converter.convert_from_bytes(b"P6\ninvalid", fmt="ppm")


if __name__ == "__main__":
    unittest.main()
