"""
Mini Font - Very small compact ASCII art font.
Height: 3, Width: 5
"""
from typing import List
from .base_font import BaseFont


class MiniFont(BaseFont):
    """Very small compact font."""

    @property
    def name(self) -> str:
        return "mini"

    @property
    def display_name(self) -> str:
        return "Mini"

    @property
    def char_height(self) -> int:
        return 3

    @property
    def char_width(self) -> int:
        return 5

    def get_supported_chars(self) -> str:
        return "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

    def get_char(self, char: str) -> List[str]:
        chars = {
            "A": [
                "/\\ ",
                "/--\\",
                "|  |",
            ],
            "B": [
                "|#\\ ",
                "|#| ",
                "|#/ ",
            ],
            "C": [
                " /\\ ",
                "|   ",
                " \\/ ",
            ],
            "D": [
                "|#\\ ",
                "|  |",
                "|#/ ",
            ],
            "E": [
                "|=== ",
                "|==  ",
                "|=== ",
            ],
            "F": [
                "|=== ",
                "|==  ",
                "|    ",
            ],
            "G": [
                " /\\ ",
                "| / ",
                " \\/ ",
            ],
            "H": [
                "|  |",
                "|--|",
                "|  |",
            ],
            "I": [
                "=== ",
                " |  ",
                "=== ",
            ],
            "J": [
                "  | ",
                "  | ",
                "\\/  ",
            ],
            "K": [
                "|/ ",
                "|/ ",
                "|\\ ",
            ],
            "L": [
                "|   ",
                "|   ",
                "|=== ",
            ],
            "M": [
                "|\\/|",
                "|  |",
                "|  |",
            ],
            "N": [
                "|\\ |",
                "| \\|",
                "|  |",
            ],
            "O": [
                "/\\ ",
                "|  |",
                "\\/ ",
            ],
            "P": [
                "|#\\ ",
                "|#/ ",
                "|   ",
            ],
            "Q": [
                "/\\ ",
                "|\\|",
                "\\/ ",
            ],
            "R": [
                "|#\\ ",
                "|#/ ",
                "|\\ ",
            ],
            "S": [
                " /\\ ",
                " /\\ ",
                "\\/ ",
            ],
            "T": [
                "====",
                " |  ",
                " |  ",
            ],
            "U": [
                "|  |",
                "|  |",
                " \\/ ",
            ],
            "V": [
                "\\  /",
                " \\/ ",
                "  V ",
            ],
            "W": [
                "|  |",
                "|  |",
                " V V",
            ],
            "X": [
                "\\  /",
                " \\/ ",
                "/  \\",
            ],
            "Y": [
                "\\  /",
                " \\/ ",
                "  | ",
            ],
            "Z": [
                "====",
                " /  ",
                "/   ",
            ],
            "0": [
                "/\\ ",
                "|  |",
                "\\/ ",
            ],
            "1": [
                "/| ",
                " | ",
                "=== ",
            ],
            "2": [
                " /\\ ",
                " /  ",
                "====",
            ],
            "3": [
                "/\\ ",
                " \\/",
                "\\/ ",
            ],
            "4": [
                "|  |",
                "====",
                "  | ",
            ],
            "5": [
                "=== ",
                "|== ",
                "=== ",
            ],
            "6": [
                " /\\ ",
                "|== ",
                " \\/ ",
            ],
            "7": [
                "====",
                "  / ",
                " /  ",
            ],
            "8": [
                "/\\ ",
                "\\/ ",
                "/\\ ",
            ],
            "9": [
                "/\\ ",
                "\\/|",
                " \\/ ",
            ],
        }
        result = chars.get(char)
        if result is None:
            return ["?" * self.char_width] * self.char_height
        return [row.ljust(self.char_width) for row in result]
