#!/usr/bin/env python3
"""ArtForge Demo - Showcase all features."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from artforge.converters.text_converter import TextConverter
from artforge.renderers.color import ColorRenderer
from artforge.renderers.html import HTMLRenderer
from artforge.renderers.svg import SVGRenderer
from artforge.utils.terminal import Terminal
from artforge.fonts import list_fonts

def main():
    print("=" * 60)
    print("  ArtForge - ASCII Art Intelligent Generation Engine")
    print("=" * 60)
    
    # Show available fonts
    print("\nAvailable Fonts:")
    for font_info in list_fonts():
        print(f"  * {font_info['display_name']} ({font_info['name']}) - {font_info['char_height']}x{font_info['char_width']}")
    
    # Demo text conversion
    converter = TextConverter()
    print("\nText to ASCII Art Demo:")
    print("-" * 40)
    
    sample_text = "ArtForge"
    for font_info in list_fonts():
        print(f"\n  [{font_info['name']}]")
        result = converter.convert(sample_text, font=font_info['name'])
        for line in result.split('\n'):
            print(f"    {line}")
    
    # Demo colored output
    print("\nRainbow Demo:")
    renderer = ColorRenderer()
    art = converter.convert("HELLO", font="standard")
    print(renderer.render_rainbow(art))
    
    # Demo border
    print("\nBorder Demo:")
    bordered = converter.convert_with_border("ArtForge", font="standard", border_style="round")
    print(bordered)
    
    print("\nDemo complete!")

if __name__ == "__main__":
    main()
