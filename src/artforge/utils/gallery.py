"""
ASCII art gallery manager.
Stores and retrieves ASCII art with metadata using JSON + text files.
"""

import json
import os
from typing import Dict, List, Optional


class Gallery:
    """Manages a local gallery of saved ASCII art pieces."""

    def __init__(self, gallery_dir: str = "~/.artforge/gallery"):
        """
        Initialize Gallery with a storage directory.

        Args:
            gallery_dir: Directory path for storing gallery items.
                         Defaults to ~/.artforge/gallery.
        """
        self._gallery_dir = os.path.expanduser(gallery_dir)
        self._art_dir = os.path.join(self._gallery_dir, "art")
        self._meta_file = os.path.join(self._gallery_dir, "metadata.json")
        self._ensure_dirs()

    def save(self, name: str, content: str, tags: Optional[List[str]] = None) -> None:
        """
        Save ASCII art to the gallery.

        Args:
            name: Name/identifier for the art piece.
            content: The ASCII art content.
            tags: Optional list of tags for categorization.
        """
        safe_name = self._safe_filename(name)
        art_path = os.path.join(self._art_dir, f"{safe_name}.txt")

        # Save art content
        with open(art_path, "w", encoding="utf-8") as f:
            f.write(content)

        # Update metadata
        metadata = self._load_metadata()
        metadata[name] = {
            "name": name,
            "filename": f"{safe_name}.txt",
            "tags": tags or [],
        }
        self._save_metadata(metadata)

    def load(self, name: str) -> Optional[str]:
        """
        Load ASCII art from the gallery.

        Args:
            name: Name of the art piece to load.

        Returns:
            ASCII art content, or None if not found.
        """
        metadata = self._load_metadata()
        if name not in metadata:
            return None

        filename = metadata[name]["filename"]
        art_path = os.path.join(self._art_dir, filename)

        if not os.path.isfile(art_path):
            return None

        with open(art_path, "r", encoding="utf-8") as f:
            return f.read()

    def list_all(self) -> List[Dict]:
        """
        List all saved gallery items.

        Returns:
            List of dicts with 'name', 'tags', and 'filename' keys.
        """
        metadata = self._load_metadata()
        result = []
        for name, info in metadata.items():
            result.append({
                "name": info["name"],
                "tags": info.get("tags", []),
                "filename": info.get("filename", ""),
            })
        return result

    def delete(self, name: str) -> bool:
        """
        Delete an item from the gallery.

        Args:
            name: Name of the art piece to delete.

        Returns:
            True if deleted, False if not found.
        """
        metadata = self._load_metadata()
        if name not in metadata:
            return False

        # Delete art file
        filename = metadata[name]["filename"]
        art_path = os.path.join(self._art_dir, filename)
        if os.path.isfile(art_path):
            os.remove(art_path)

        # Remove from metadata
        del metadata[name]
        self._save_metadata(metadata)

        return True

    def search(self, tag: str) -> List[Dict]:
        """
        Search gallery items by tag.

        Args:
            tag: Tag to search for.

        Returns:
            List of matching items as dicts.
        """
        metadata = self._load_metadata()
        results = []
        tag_lower = tag.lower()
        for name, info in metadata.items():
            item_tags = info.get("tags", [])
            if any(t.lower() == tag_lower for t in item_tags):
                results.append({
                    "name": info["name"],
                    "tags": item_tags,
                    "filename": info.get("filename", ""),
                })
        return results

    def _ensure_dirs(self) -> None:
        """Create gallery directories if they don't exist."""
        os.makedirs(self._art_dir, exist_ok=True)

    def _load_metadata(self) -> Dict:
        """Load metadata from JSON file."""
        if os.path.isfile(self._meta_file):
            try:
                with open(self._meta_file, "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return {}
        return {}

    def _save_metadata(self, metadata: Dict) -> None:
        """Save metadata to JSON file."""
        with open(self._meta_file, "w", encoding="utf-8") as f:
            json.dump(metadata, f, indent=2, ensure_ascii=False)

    @staticmethod
    def _safe_filename(name: str) -> str:
        """
        Convert a name to a safe filename.

        Args:
            name: Original name.

        Returns:
            Safe filename string.
        """
        safe = ""
        for ch in name:
            if ch.isalnum() or ch in ("-", "_", " "):
                safe += ch
            else:
                safe += "_"
        return safe.strip().replace(" ", "_") or "unnamed"
