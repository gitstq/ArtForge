"""Tests for ArtForge utility modules."""

import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from artforge.utils.terminal import Terminal
from artforge.utils.file_utils import FileUtils
from artforge.utils.gallery import Gallery


class TestTerminal(unittest.TestCase):
    """Test cases for Terminal utilities."""

    def test_get_size_returns_positive(self):
        """Test terminal size returns positive values."""
        width, height = Terminal.get_size()
        self.assertGreater(width, 0)
        self.assertGreater(height, 0)

    def test_center_text(self):
        """Test text centering."""
        result = Terminal.center_text("hello")
        self.assertIsInstance(result, str)
        self.assertIn("hello", result)

    def test_center_multiline(self):
        """Test centering multi-line text."""
        result = Terminal.center_text("AB\nCD")
        self.assertIsInstance(result, str)
        lines = result.split("\n")
        self.assertEqual(len(lines), 2)

    def test_progress_bar_zero(self):
        """Test progress bar at zero."""
        result = Terminal.progress_bar(0, 100)
        self.assertIn("0%", result)
        self.assertIn("[", result)

    def test_progress_bar_half(self):
        """Test progress bar at 50%."""
        result = Terminal.progress_bar(50, 100)
        self.assertIn("50%", result)

    def test_progress_bar_full(self):
        """Test progress bar at 100%."""
        result = Terminal.progress_bar(100, 100)
        self.assertIn("100%", result)

    def test_progress_bar_zero_total(self):
        """Test progress bar with zero total."""
        result = Terminal.progress_bar(0, 0)
        self.assertIn("0%", result)

    def test_supports_color(self):
        """Test color support check returns bool."""
        result = Terminal.supports_color()
        self.assertIsInstance(result, bool)

    def test_clear(self):
        """Test clear doesn't raise error."""
        # Just make sure it doesn't crash
        Terminal.clear()


class TestFileUtils(unittest.TestCase):
    """Test cases for FileUtils."""

    def test_save_and_load_text(self):
        """Test saving and loading text."""
        with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
            path = f.name
        try:
            FileUtils.save_text("hello world", path)
            result = FileUtils.load_text(path)
            self.assertEqual(result, "hello world")
        finally:
            os.unlink(path)

    def test_save_and_load_unicode(self):
        """Test saving and loading unicode text."""
        with tempfile.NamedTemporaryFile(suffix=".txt", delete=False) as f:
            path = f.name
        try:
            content = "ASCII Art - ASCII艺术"
            FileUtils.save_text(content, path)
            result = FileUtils.load_text(path)
            self.assertEqual(result, content)
        finally:
            os.unlink(path)

    def test_get_file_extension(self):
        """Test getting file extension."""
        self.assertEqual(FileUtils.get_file_extension("test.txt"), ".txt")
        self.assertEqual(FileUtils.get_file_extension("test.HTML"), ".html")
        self.assertEqual(FileUtils.get_file_extension("noext"), "")

    def test_ensure_dir(self):
        """Test directory creation."""
        with tempfile.TemporaryDirectory() as tmpdir:
            nested = os.path.join(tmpdir, "a", "b", "c", "file.txt")
            FileUtils.ensure_dir(nested)
            self.assertTrue(os.path.isdir(os.path.join(tmpdir, "a", "b", "c")))

    def test_load_nonexistent_raises_error(self):
        """Test loading nonexistent file raises error."""
        with self.assertRaises(FileNotFoundError):
            FileUtils.load_text("/nonexistent/file.txt")

    def test_save_html(self):
        """Test saving HTML content."""
        with tempfile.NamedTemporaryFile(suffix=".html", delete=False) as f:
            path = f.name
        try:
            FileUtils.save_html("<html><body>test</body></html>", path)
            result = FileUtils.load_text(path)
            self.assertIn("<html>", result)
        finally:
            os.unlink(path)


class TestGallery(unittest.TestCase):
    """Test cases for Gallery."""

    def setUp(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            self.gallery_dir = tmpdir
        self.gallery = Gallery(gallery_dir=self.gallery_dir)

    def test_save_and_load(self):
        """Test saving and loading art."""
        self.gallery.save("test_art", "** hello **", tags=["demo", "test"])
        result = self.gallery.load("test_art")
        self.assertEqual(result, "** hello **")

    def test_load_nonexistent(self):
        """Test loading nonexistent art returns None."""
        result = self.gallery.load("nonexistent")
        self.assertIsNone(result)

    def test_list_all(self):
        """Test listing all gallery items."""
        self.gallery.save("art1", "content1", tags=["tag1"])
        self.gallery.save("art2", "content2", tags=["tag2"])
        items = self.gallery.list_all()
        self.assertEqual(len(items), 2)

    def test_list_empty(self):
        """Test listing empty gallery."""
        items = self.gallery.list_all()
        self.assertEqual(len(items), 0)

    def test_delete(self):
        """Test deleting gallery item."""
        self.gallery.save("to_delete", "content")
        result = self.gallery.delete("to_delete")
        self.assertTrue(result)
        self.assertIsNone(self.gallery.load("to_delete"))

    def test_delete_nonexistent(self):
        """Test deleting nonexistent item returns False."""
        result = self.gallery.delete("nonexistent")
        self.assertFalse(result)

    def test_search_by_tag(self):
        """Test searching by tag."""
        self.gallery.save("art1", "c1", tags=["python", "demo"])
        self.gallery.save("art2", "c2", tags=["java", "demo"])
        self.gallery.save("art3", "c3", tags=["python"])

        results = self.gallery.search("python")
        self.assertEqual(len(results), 2)

        results = self.gallery.search("java")
        self.assertEqual(len(results), 1)

    def test_search_no_results(self):
        """Test search with no results."""
        self.gallery.save("art1", "c1", tags=["demo"])
        results = self.gallery.search("nonexistent")
        self.assertEqual(len(results), 0)

    def test_save_with_empty_tags(self):
        """Test saving without tags."""
        self.gallery.save("no_tags", "content")
        items = self.gallery.list_all()
        self.assertEqual(len(items), 1)
        self.assertEqual(items[0]["tags"], [])


if __name__ == "__main__":
    unittest.main()
