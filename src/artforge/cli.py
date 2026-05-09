"""
ArtForge CLI - Command-line interface for ASCII art generation.
"""

import argparse
import sys
import os

from .converters.text_converter import TextConverter
from .converters.image_converter import ImageConverter
from .renderers.color import ColorRenderer
from .renderers.html import HTMLRenderer
from .renderers.svg import SVGRenderer
from .utils.terminal import Terminal
from .utils.file_utils import FileUtils
from .utils.gallery import Gallery
from .fonts import list_fonts, get_font


def main() -> int:
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        prog="artforge",
        description="ArtForge - Lightweight Terminal ASCII Art Intelligent Generation Engine",
    )
    parser.add_argument(
        "-V", "--version",
        action="version",
        version=f"ArtForge v1.0.0",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # --- text command ---
    text_parser = subparsers.add_parser(
        "text",
        help="Convert text to ASCII art",
        description="Convert text to ASCII art using various fonts.",
    )
    text_parser.add_argument("text", nargs="?", default="Hello", help="Text to convert")
    text_parser.add_argument(
        "-f", "--font",
        default="standard",
        help="Font to use (default: standard)",
    )
    text_parser.add_argument(
        "-s", "--spacing",
        type=int,
        default=1,
        help="Spacing between characters (default: 1)",
    )
    text_parser.add_argument(
        "-c", "--color",
        default="",
        help="Text color (named or hex, e.g. 'red' or '#ff0000')",
    )
    text_parser.add_argument(
        "--rainbow",
        action="store_true",
        help="Apply rainbow gradient",
    )
    text_parser.add_argument(
        "-o", "--output",
        default="",
        help="Output file path (default: stdout)",
    )
    text_parser.add_argument(
        "-b", "--border",
        default="",
        help="Add border (round, square, double, star, dash)",
    )
    text_parser.add_argument(
        "--list-fonts",
        action="store_true",
        help="List available fonts",
    )

    # --- image command ---
    image_parser = subparsers.add_parser(
        "image",
        help="Convert image to ASCII art",
        description="Convert an image file to ASCII art.",
    )
    image_parser.add_argument("image_path", help="Path to image file")
    image_parser.add_argument(
        "-W", "--width",
        type=int,
        default=80,
        help="Output width in characters (default: 80)",
    )
    image_parser.add_argument(
        "-H", "--height",
        type=int,
        default=0,
        help="Output height (0 = auto, default: 0)",
    )
    image_parser.add_argument(
        "--charset",
        default="standard",
        help="Character set preset (standard, detailed, blocks, binary, minimal)",
    )
    image_parser.add_argument(
        "-c", "--color",
        default="",
        help="Text color",
    )
    image_parser.add_argument(
        "--invert",
        action="store_true",
        help="Invert character mapping",
    )
    image_parser.add_argument(
        "-o", "--output",
        default="",
        help="Output file path",
    )

    # --- list command ---
    list_parser = subparsers.add_parser(
        "list",
        help="List available fonts",
        description="List all available ASCII art fonts.",
    )

    # --- gallery command ---
    gallery_parser = subparsers.add_parser(
        "gallery",
        help="Gallery management",
        description="Manage saved ASCII art gallery.",
    )
    gallery_subparsers = gallery_parser.add_subparsers(dest="gallery_command")

    # gallery save
    gallery_save = gallery_subparsers.add_parser("save", help="Save ASCII art to gallery")
    gallery_save.add_argument("name", help="Name for the art piece")
    gallery_save.add_argument("-t", "--tags", nargs="*", default=[], help="Tags")
    gallery_save.add_argument("-i", "--input", default="", help="Input file path")

    # gallery load
    gallery_load = gallery_subparsers.add_parser("load", help="Load ASCII art from gallery")
    gallery_load.add_argument("name", help="Name of the art piece")

    # gallery list
    gallery_list_cmd = gallery_subparsers.add_parser("list", help="List gallery items")

    # gallery delete
    gallery_delete = gallery_subparsers.add_parser("delete", help="Delete from gallery")
    gallery_delete.add_argument("name", help="Name of the art piece")

    # gallery search
    gallery_search = gallery_subparsers.add_parser("search", help="Search gallery by tag")
    gallery_search.add_argument("tag", help="Tag to search for")

    # --- export command ---
    export_parser = subparsers.add_parser(
        "export",
        help="Export to HTML/SVG",
        description="Export ASCII art to HTML or SVG format.",
    )
    export_parser.add_argument("input_file", help="Input text file with ASCII art")
    export_parser.add_argument(
        "--format",
        choices=["html", "svg"],
        default="html",
        help="Output format (default: html)",
    )
    export_parser.add_argument(
        "-c", "--color",
        default="#00ff00",
        help="Text color (default: #00ff00)",
    )
    export_parser.add_argument(
        "--bg-color",
        default="#1a1a2e",
        help="Background color (default: #1a1a2e)",
    )
    export_parser.add_argument(
        "-o", "--output",
        default="",
        help="Output file path",
    )

    # --- preview command ---
    preview_parser = subparsers.add_parser(
        "preview",
        help="Preview fonts with sample text",
        description="Preview all fonts or a specific font with sample text.",
    )
    preview_parser.add_argument(
        "--text",
        default="Hello",
        help="Sample text (default: Hello)",
    )
    preview_parser.add_argument(
        "-f", "--font",
        default="all",
        help="Font to preview, or 'all' for all fonts (default: all)",
    )

    args = parser.parse_args()

    if not args.command:
        parser.print_help()
        return 0

    try:
        return _handle_command(args)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1


def _handle_command(args) -> int:
    """Route command to appropriate handler."""
    handlers = {
        "text": _handle_text,
        "image": _handle_image,
        "list": _handle_list,
        "gallery": _handle_gallery,
        "export": _handle_export,
        "preview": _handle_preview,
    }

    handler = handlers.get(args.command)
    if handler is None:
        print(f"Unknown command: {args.command}", file=sys.stderr)
        return 1

    return handler(args)


def _get_output_text(text: str) -> str:
    """Strip ANSI codes if output is piped."""
    if not sys.stdout.isatty():
        return ColorRenderer.strip_ansi(text)
    return text


def _write_or_print(content: str, output_path: str) -> None:
    """Write to file or print to stdout."""
    if output_path:
        FileUtils.ensure_dir(output_path)
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Output saved to: {output_path}")
    else:
        print(_get_output_text(content))


def _handle_text(args) -> int:
    """Handle 'text' command."""
    # List fonts mode
    if args.list_fonts:
        return _handle_list(args)

    converter = TextConverter()
    renderer = ColorRenderer()

    if args.border:
        result = converter.convert_with_border(
            args.text, font=args.font, border_style=args.border
        )
    else:
        result = converter.convert(args.text, font=args.font, spacing=args.spacing)

    if args.rainbow:
        result = renderer.render_rainbow(result)
    elif args.color:
        result = renderer.render(result, color=args.color)

    _write_or_print(result, args.output)
    return 0


def _handle_image(args) -> int:
    """Handle 'image' command."""
    converter = ImageConverter()
    renderer = ColorRenderer()

    # Set charset
    try:
        converter.set_charset(args.charset)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    try:
        result = converter.convert(
            args.image_path,
            width=args.width,
            height=args.height,
        )
    except (FileNotFoundError, ValueError) as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    if args.invert:
        lines = result.split("\n")
        inverted_lines = [line[::-1] for line in lines]
        result = "\n".join(inverted_lines)

    if args.color:
        result = renderer.render(result, color=args.color)

    _write_or_print(result, args.output)
    return 0


def _handle_list(args) -> int:
    """Handle 'list' command."""
    fonts = list_fonts()
    print(f"\n  Available Fonts ({len(fonts)}):\n")
    print(f"  {'Name':<12} {'Display Name':<18} {'Size':<10} {'Chars'}")
    print(f"  {'-'*12} {'-'*18} {'-'*10} {'-'*10}")
    for font_info in fonts:
        print(
            f"  {font_info['name']:<12} {font_info['display_name']:<18} "
            f"{font_info['char_height']}x{font_info['char_width']:<7} "
            f"{font_info['supported_chars_count']}"
        )
    print()
    return 0


def _handle_gallery(args) -> int:
    """Handle 'gallery' subcommands."""
    gallery = Gallery()

    if not args.gallery_command:
        print("Please specify a gallery subcommand. Use 'artforge gallery -h' for help.")
        return 1

    if args.gallery_command == "save":
        # Read content from stdin or file
        if args.input:
            try:
                content = FileUtils.load_text(args.input)
            except FileNotFoundError:
                print(f"Error: File not found: {args.input}", file=sys.stderr)
                return 1
        elif not sys.stdin.isatty():
            content = sys.stdin.read()
        else:
            print("Error: Provide content via --input or pipe to stdin.", file=sys.stderr)
            return 1

        gallery.save(args.name, content, tags=args.tags)
        print(f"Saved '{args.name}' to gallery.")
        return 0

    elif args.gallery_command == "load":
        content = gallery.load(args.name)
        if content is None:
            print(f"Error: '{args.name}' not found in gallery.", file=sys.stderr)
            return 1
        print(_get_output_text(content))
        return 0

    elif args.gallery_command == "list":
        items = gallery.list_all()
        if not items:
            print("Gallery is empty.")
            return 0
        print(f"\n  Gallery ({len(items)} items):\n")
        for item in items:
            tags_str = ", ".join(item["tags"]) if item["tags"] else "no tags"
            print(f"  - {item['name']}  [{tags_str}]")
        print()
        return 0

    elif args.gallery_command == "delete":
        if gallery.delete(args.name):
            print(f"Deleted '{args.name}' from gallery.")
        else:
            print(f"Error: '{args.name}' not found in gallery.", file=sys.stderr)
            return 1
        return 0

    elif args.gallery_command == "search":
        results = gallery.search(args.tag)
        if not results:
            print(f"No items found with tag '{args.tag}'.")
            return 0
        print(f"\n  Results for tag '{args.tag}' ({len(results)} items):\n")
        for item in results:
            tags_str = ", ".join(item["tags"]) if item["tags"] else ""
            print(f"  - {item['name']}  [{tags_str}]")
        print()
        return 0

    return 1


def _handle_export(args) -> int:
    """Handle 'export' command."""
    try:
        content = FileUtils.load_text(args.input_file)
    except FileNotFoundError:
        print(f"Error: File not found: {args.input_file}", file=sys.stderr)
        return 1

    # Determine output path
    if args.output:
        output_path = args.output
    else:
        base = os.path.splitext(args.input_file)[0]
        ext = "html" if args.format == "html" else "svg"
        output_path = f"{base}.{ext}"

    if args.format == "html":
        renderer = HTMLRenderer()
        renderer.export(
            content,
            filepath=output_path,
            color=args.color,
            bg_color=args.bg_color,
        )
    else:
        renderer = SVGRenderer()
        renderer.export(
            content,
            filepath=output_path,
            color=args.color,
            bg_color=args.bg_color,
        )

    print(f"Exported to: {output_path}")
    return 0


def _handle_preview(args) -> int:
    """Handle 'preview' command."""
    converter = TextConverter()
    renderer = ColorRenderer()
    fonts = list_fonts()

    if args.font != "all":
        # Preview specific font
        try:
            font_obj = get_font(args.font)
            result = converter.convert(args.text, font=args.font)
            print(f"\n  [{font_obj.display_name} ({font_obj.name})]\n")
            print(renderer.render(result, color="cyan"))
            return 0
        except ValueError as e:
            print(f"Error: {e}", file=sys.stderr)
            return 1

    # Preview all fonts
    print(f"\n  Preview: '{args.text}'\n")
    for font_info in fonts:
        try:
            result = converter.convert(args.text, font=font_info["name"])
            print(f"  [{font_info['display_name']}] ({font_info['name']}):")
            for line in result.split("\n"):
                print(f"    {line}")
            print()
        except Exception as e:
            print(f"  Error with font '{font_info['name']}': {e}")

    return 0
