"""
Font Registry - Central registry for managing ASCII art fonts.
"""
from typing import Dict, List, Optional, Type
from .base_font import BaseFont


class FontRegistry:
    """Singleton registry for ASCII art fonts."""

    _instance = None
    _fonts: Dict[str, BaseFont] = {}

    def __new__(cls) -> "FontRegistry":
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._fonts = {}
        return cls._instance

    def register(self, font: BaseFont) -> None:
        """Register a font instance."""
        self._fonts[font.name] = font

    def get(self, name: str) -> Optional[BaseFont]:
        """Get a font by name."""
        return self._fonts.get(name.lower())

    def list_fonts(self) -> List[Dict]:
        """List all registered fonts with metadata."""
        return [font.get_info() for font in self._fonts.values()]

    def list_font_names(self) -> List[str]:
        """List all registered font names."""
        return list(self._fonts.keys())

    @classmethod
    def reset(cls) -> None:
        """Reset the registry (useful for testing)."""
        if cls._instance:
            cls._instance._fonts = {}


def get_font(name: str = "standard") -> BaseFont:
    """Get a font by name, auto-initializing the registry if needed."""
    registry = FontRegistry()
    if not registry.list_font_names():
        _initialize_default_fonts()
    font = registry.get(name)
    if font is None:
        available = ", ".join(registry.list_font_names())
        raise ValueError(f"Font '{name}' not found. Available fonts: {available}")
    return font


def list_fonts() -> List[Dict]:
    """List all available fonts."""
    registry = FontRegistry()
    if not registry.list_font_names():
        _initialize_default_fonts()
    return registry.list_fonts()


def _initialize_default_fonts() -> None:
    """Initialize all built-in fonts."""
    from .standard import StandardFont
    from .banner import BannerFont
    from .slant import SlantFont
    from .block import BlockFont
    from .shadow import ShadowFont
    from .speed import SpeedFont
    from .star import StarFont
    from .mini import MiniFont
    from .bubble import BubbleFont

    registry = FontRegistry()
    for font_cls in [
        StandardFont,
        BannerFont,
        SlantFont,
        BlockFont,
        ShadowFont,
        SpeedFont,
        StarFont,
        MiniFont,
        BubbleFont,
    ]:
        registry.register(font_cls())
