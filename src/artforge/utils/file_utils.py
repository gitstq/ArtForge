"""
File utility functions for ArtForge.
Provides file I/O helpers and path operations.
"""

import json
import os
from typing import Optional


class FileUtils:
    """Utility class for file operations."""

    @staticmethod
    def save_text(content: str, filepath: str) -> None:
        """
        Save text content to a file.

        Args:
            content: Text content to save.
            filepath: Output file path.
        """
        FileUtils.ensure_dir(filepath)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

    @staticmethod
    def load_text(filepath: str) -> str:
        """
        Load text content from a file.

        Args:
            filepath: Path to the file.

        Returns:
            File content as a string.

        Raises:
            FileNotFoundError: If the file does not exist.
        """
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()

    @staticmethod
    def save_html(content: str, filepath: str) -> None:
        """
        Save HTML content to a file.

        Args:
            content: HTML content to save.
            filepath: Output file path.
        """
        FileUtils.ensure_dir(filepath)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write(content)

    @staticmethod
    def get_file_extension(filepath: str) -> str:
        """
        Get the file extension from a path.

        Args:
            filepath: File path.

        Returns:
            Lowercase file extension including the dot (e.g. '.txt'),
            or empty string if no extension.
        """
        _, ext = os.path.splitext(filepath)
        return ext.lower()

    @staticmethod
    def ensure_dir(filepath: str) -> None:
        """
        Ensure the directory for a file path exists.

        Args:
            filepath: File path whose parent directory should exist.
        """
        dirpath = os.path.dirname(filepath)
        if dirpath:
            os.makedirs(dirpath, exist_ok=True)
