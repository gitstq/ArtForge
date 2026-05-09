"""
Image to ASCII art converter.
Supports BMP/PPM natively and PIL/Pillow when available.
Uses pure Python for image processing with zero required dependencies.
"""

import os
import struct
from typing import Optional


class ImageConverter:
    """Converts images to ASCII art using character density mapping."""

    # Character set presets ordered from lightest to darkest
    CHARSET_PRESETS = {
        "standard": " .:-=+*#%@",
        "detailed": " .'`^\",:;Il!i><~+_-?][}{1)(|/tfjrxnuvczXYUJCLQ0OZmwqpdbkhao*#MW&8%B@$",
        "blocks": " ░▒▓█",
        "binary": " @",
        "minimal": " .#",
    }

    def __init__(self):
        """Initialize ImageConverter with default settings."""
        self._charset = self.CHARSET_PRESETS["standard"]
        self._pil_available = self._check_pil()

    def convert(
        self,
        image_path: str,
        width: int = 80,
        height: int = 0,
        chars: str = "",
    ) -> str:
        """
        Convert an image file to ASCII art.

        Args:
            image_path: Path to the image file.
            width: Target output width in characters.
            height: Target output height (0 = auto-calculate based on aspect ratio).
            chars: Custom character set (empty = use current charset).

        Returns:
            ASCII art string.

        Raises:
            FileNotFoundError: If the image file does not exist.
            ValueError: If the image format is not supported.
        """
        if not os.path.isfile(image_path):
            raise FileNotFoundError(f"Image file not found: {image_path}")

        if chars:
            charset = chars
        else:
            charset = self._charset

        # Load image
        pixels, img_width, img_height = self._load_image(image_path)

        # Calculate output dimensions
        if height <= 0:
            # Auto-calculate height maintaining aspect ratio
            # Characters are roughly twice as tall as they are wide
            aspect_ratio = img_height / img_width
            height = int(width * aspect_ratio * 0.5)

        height = max(1, height)
        width = max(1, width)

        # Resize using nearest-neighbor
        resized = self._resize(pixels, img_width, img_height, width, height)

        # Convert to ASCII
        return self._pixels_to_ascii(resized, width, height, charset)

    def convert_from_bytes(
        self,
        image_data: bytes,
        width: int = 80,
        height: int = 0,
        chars: str = "",
        fmt: str = "bmp",
    ) -> str:
        """
        Convert image data from raw bytes to ASCII art.

        Args:
            image_data: Raw image bytes.
            width: Target output width in characters.
            height: Target output height (0 = auto-calculate).
            chars: Custom character set.
            fmt: Image format hint ('bmp', 'ppm', 'pil').

        Returns:
            ASCII art string.

        Raises:
            ValueError: If the format is not supported.
        """
        if chars:
            charset = chars
        else:
            charset = self._charset

        # Try PIL first if available and requested
        if fmt == "pil" and self._pil_available:
            pixels, img_w, img_h = self._load_with_pil_data(image_data)
        elif fmt == "ppm":
            pixels, img_w, img_h = self._parse_ppm(image_data)
        elif fmt == "bmp":
            pixels, img_w, img_h = self._parse_bmp(image_data)
        else:
            # Try to auto-detect format
            if image_data[:2] == b"BM":
                pixels, img_w, img_h = self._parse_bmp(image_data)
            elif image_data[:2] in (b"P3", b"P6", b"P5", b"P4", b"P2", b"P1"):
                pixels, img_w, img_h = self._parse_ppm(image_data)
            elif self._pil_available:
                pixels, img_w, img_h = self._load_with_pil_data(image_data)
            else:
                raise ValueError(
                    "Unable to determine image format. "
                    "Install Pillow for broader format support."
                )

        if height <= 0:
            aspect_ratio = img_h / img_w if img_w > 0 else 1
            height = int(width * aspect_ratio * 0.5)

        height = max(1, height)
        width = max(1, width)

        resized = self._resize(pixels, img_w, img_h, width, height)
        return self._pixels_to_ascii(resized, width, height, charset)

    def set_charset(self, name: str) -> None:
        """
        Set the character set to a named preset.

        Args:
            name: Preset name ('standard', 'detailed', 'blocks', 'binary', 'minimal').

        Raises:
            ValueError: If the preset name is not recognized.
        """
        if name not in self.CHARSET_PRESETS:
            raise ValueError(
                f"Unknown charset '{name}'. "
                f"Available: {', '.join(self.CHARSET_PRESETS.keys())}"
            )
        self._charset = self.CHARSET_PRESETS[name]

    def _load_image(self, path: str):
        """
        Load an image file and return pixel data.

        Args:
            path: Path to the image file.

        Returns:
            Tuple of (pixels, width, height) where pixels is a list of
            (r, g, b) tuples.

        Raises:
            ValueError: If the format is not supported.
        """
        ext = os.path.splitext(path)[1].lower()

        # Try PIL/Pillow first for broader format support
        if self._pil_available and ext not in (".bmp", ".ppm", ".pgm", ".pbm"):
            try:
                return self._load_with_pil(path)
            except Exception:
                pass  # Fall through to native loaders

        if ext == ".bmp":
            with open(path, "rb") as f:
                data = f.read()
            return self._parse_bmp(data)

        if ext in (".ppm", ".pgm", ".pbm"):
            with open(path, "rb") as f:
                data = f.read()
            return self._parse_ppm(data)

        # Try PIL as fallback
        if self._pil_available:
            try:
                return self._load_with_pil(path)
            except Exception as e:
                raise ValueError(
                    f"Cannot load image '{path}': {e}. "
                    f"Supported native formats: BMP, PPM. "
                    f"Install Pillow for broader support."
                )

        raise ValueError(
            f"Unsupported image format '{ext}'. "
            f"Supported formats: BMP, PPM. "
            f"Install Pillow for broader format support."
        )

    def _load_with_pil(self, path: str):
        """Load image using PIL/Pillow."""
        from PIL import Image  # type: ignore

        img = Image.open(path)
        img = img.convert("RGB")
        img_w, img_h = img.size
        pixels = list(img.getdata())
        return pixels, img_w, img_h

    def _load_with_pil_data(self, data: bytes):
        """Load image from bytes using PIL/Pillow."""
        from io import BytesIO
        from PIL import Image  # type: ignore

        img = Image.open(BytesIO(data))
        img = img.convert("RGB")
        img_w, img_h = img.size
        pixels = list(img.getdata())
        return pixels, img_w, img_h

    @staticmethod
    def _parse_bmp(data: bytes):
        """
        Parse BMP file data and extract pixels.

        Args:
            data: Raw BMP file bytes.

        Returns:
            Tuple of (pixels, width, height).
        """
        if data[:2] != b"BM":
            raise ValueError("Not a valid BMP file")

        # Parse BMP header
        offset = struct.unpack_from("<I", data, 10)[0]
        img_width = struct.unpack_from("<i", data, 18)[0]
        img_height = struct.unpack_from("<i", data, 22)[0]
        bits_per_pixel = struct.unpack_from("<H", data, 28)[0]

        if bits_per_pixel != 24:
            raise ValueError(
                f"Only 24-bit BMP files are supported, got {bits_per_pixel}-bit"
            )

        # Handle bottom-up or top-down
        top_down = img_height < 0
        if top_down:
            img_height = -img_height

        row_size = (img_width * 3 + 3) & ~3  # Rows are padded to 4-byte boundary

        pixels = []
        for y in range(img_height):
            if top_down:
                row_offset = offset + y * row_size
            else:
                row_offset = offset + (img_height - 1 - y) * row_size

            for x in range(img_width):
                px_offset = row_offset + x * 3
                b = data[px_offset]
                g = data[px_offset + 1]
                r = data[px_offset + 2]
                pixels.append((r, g, b))

        return pixels, img_width, img_height

    @staticmethod
    def _parse_ppm(data: bytes):
        """
        Parse PPM (P6 binary) file data and extract pixels.

        Args:
            data: Raw PPM file bytes.

        Returns:
            Tuple of (pixels, width, height).
        """
        # Parse PPM header
        pos = 0

        # Read magic number
        magic = data[0:2]
        if magic not in (b"P3", b"P6"):
            raise ValueError(f"Unsupported PPM format: {magic}")

        pos = 2

        # Skip comments and whitespace
        def skip_ws_comments(d, p):
            while p < len(d):
                if d[p:p + 1] == b"#":
                    while p < len(d) and d[p:p + 1] != b"\n":
                        p += 1
                    p += 1
                elif d[p:p + 1] in (b" ", b"\t", b"\n", b"\r"):
                    p += 1
                else:
                    break
            return p

        # Read width
        pos = skip_ws_comments(data, pos)
        width_str = b""
        while pos < len(data) and data[pos:pos + 1] not in (b" ", b"\t", b"\n", b"\r"):
            width_str += data[pos:pos + 1]
            pos += 1
        img_width = int(width_str)

        # Read height
        pos = skip_ws_comments(data, pos)
        height_str = b""
        while pos < len(data) and data[pos:pos + 1] not in (b" ", b"\t", b"\n", b"\r"):
            height_str += data[pos:pos + 1]
            pos += 1
        img_height = int(height_str)

        # Read max value
        pos = skip_ws_comments(data, pos)
        maxval_str = b""
        while pos < len(data) and data[pos:pos + 1] not in (b" ", b"\t", b"\n", b"\r"):
            maxval_str += data[pos:pos + 1]
            pos += 1
        maxval = int(maxval_str)

        pos += 1  # Skip single whitespace after maxval

        pixels = []

        if magic == b"P6":
            # Binary format
            for _ in range(img_width * img_height):
                if maxval > 255:
                    r = (data[pos] << 8) | data[pos + 1]
                    g = (data[pos + 2] << 8) | data[pos + 3]
                    b = (data[pos + 4] << 8) | data[pos + 5]
                    pos += 6
                else:
                    r = data[pos]
                    g = data[pos + 1]
                    b = data[pos + 2]
                    pos += 3
                # Normalize to 0-255
                r = int(r * 255 / maxval)
                g = int(g * 255 / maxval)
                b = int(b * 255 / maxval)
                pixels.append((r, g, b))
        else:
            # ASCII format (P3)
            values = data[pos:].split()
            idx = 0
            for _ in range(img_width * img_height):
                r = int(values[idx]) * 255 // maxval
                g = int(values[idx + 1]) * 255 // maxval
                b = int(values[idx + 2]) * 255 // maxval
                pixels.append((r, g, b))
                idx += 3

        return pixels, img_width, img_height

    @staticmethod
    def _resize(pixels, src_w, src_h, dst_w, dst_h):
        """
        Resize pixel data using nearest-neighbor interpolation.

        Args:
            pixels: List of (r, g, b) tuples (src_w * src_h elements).
            src_w: Source width.
            src_h: Source height.
            dst_w: Destination width.
            dst_h: Destination height.

        Returns:
            List of (r, g, b) tuples (dst_w * dst_h elements).
        """
        resized = []
        for y in range(dst_h):
            src_y = int(y * src_h / dst_h)
            src_y = min(src_y, src_h - 1)
            for x in range(dst_w):
                src_x = int(x * src_w / dst_w)
                src_x = min(src_x, src_w - 1)
                resized.append(pixels[src_y * src_w + src_x])
        return resized

    @staticmethod
    def _pixels_to_ascii(pixels, width, height, charset):
        """
        Convert pixel data to ASCII art string.

        Uses luminance formula: 0.299*R + 0.587*G + 0.114*B

        Args:
            pixels: List of (r, g, b) tuples.
            width: Output width in characters.
            height: Output height in characters.
            charset: Character set ordered from lightest to darkest.

        Returns:
            ASCII art string.
        """
        lines = []
        char_count = len(charset)

        for y in range(height):
            line = []
            for x in range(width):
                r, g, b = pixels[y * width + x]
                # Luminance formula
                luminance = 0.299 * r + 0.587 * g + 0.114 * b
                # Map luminance (0-255) to character index
                char_idx = int(luminance / 256 * char_count)
                char_idx = max(0, min(char_idx, char_count - 1))
                line.append(charset[char_idx])
            lines.append("".join(line))

        return "\n".join(lines)

    @staticmethod
    def _check_pil() -> bool:
        """Check if PIL/Pillow is available."""
        try:
            from PIL import Image  # noqa: F401
            return True
        except ImportError:
            return False
