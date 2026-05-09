"""
Bubble Font - Rounded bubble-style ASCII art font using ( ) | _ characters.
Height: 4, Width: 6
"""
from typing import List
from .base_font import BaseFont


class BubbleFont(BaseFont):
    """Rounded bubble font using ( ) | _ characters."""

    @property
    def name(self) -> str:
        return "bubble"

    @property
    def display_name(self) -> str:
        return "Bubble"

    @property
    def char_height(self) -> int:
        return 4

    @property
    def char_width(self) -> int:
        return 6

    def get_supported_chars(self) -> str:
        return "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

    def get_char(self, char: str) -> List[str]:
        chars = {
            "A": [
                " _  _ ",
                "| || |",
                "|_||_|",
                "    | ",
            ],
            "B": [
                "|##  ",
                "|_   ",
                "|    ",
                "|##| ",
            ],
            "C": [
                " ___ ",
                "|    ",
                "|    ",
                "|___ ",
            ],
            "D": [
                "|#   ",
                "|    ",
                "|    ",
                "|#|  ",
            ],
            "E": [
                "____ ",
                "|___ ",
                "|    ",
                "|____",
            ],
            "F": [
                "____ ",
                "|___ ",
                "|    ",
                "|    ",
            ],
            "G": [
                " ___ ",
                "|  _ ",
                "| | |",
                "|___|",
            ],
            "H": [
                "|   |",
                "|___|",
                "|   |",
                "|   |",
            ],
            "I": [
                "___ ",
                " |  ",
                " |  ",
                "|_| ",
            ],
            "J": [
                "   | ",
                "   | ",
                " _ | ",
                "|__| ",
            ],
            "K": [
                "|  / ",
                "| /  ",
                "|/   ",
                "| \\  ",
            ],
            "L": [
                "|    ",
                "|    ",
                "|    ",
                "|____",
            ],
            "M": [
                "|   |",
                "|# #|",
                "| | |",
                "|   |",
            ],
            "N": [
                "|\\  |",
                "| \\ |",
                "|  \\|",
                "|   |",
            ],
            "O": [
                " ___ ",
                "|   |",
                "|   |",
                "|___|",
            ],
            "P": [
                "|##  ",
                "|_   ",
                "|    ",
                "|    ",
            ],
            "Q": [
                " ___ ",
                "|   |",
                "|  _|",
                "|___|",
            ],
            "R": [
                "|##  ",
                "|_   ",
                "|  \\ ",
                "|   |",
            ],
            "S": [
                " ___ ",
                "|    ",
                " ___|",
                "|___ ",
            ],
            "T": [
                "_____",
                "  |  ",
                "  |  ",
                "  |  ",
            ],
            "U": [
                "|   |",
                "|   |",
                "|   |",
                "|___|",
            ],
            "V": [
                "|   |",
                "|   |",
                " \\ / ",
                "  V  ",
            ],
            "W": [
                "|   |",
                "|   |",
                "| | |",
                "|_|_|",
            ],
            "X": [
                "|   |",
                " \\ / ",
                " / \\ ",
                "|   |",
            ],
            "Y": [
                "|   |",
                " \\ / ",
                "  |  ",
                "  |  ",
            ],
            "Z": [
                "____ ",
                "  /  ",
                " /   ",
                "|____",
            ],
            "0": [
                " ___ ",
                "| _ |",
                "|   |",
                "|___|",
            ],
            "1": [
                " /|  ",
                "  |  ",
                "  |  ",
                " ___|",
            ],
            "2": [
                " ___ ",
                "|_  |",
                "  | |",
                "|___|",
            ],
            "3": [
                "___ ",
                " __)|",
                "|    ",
                "|___|",
            ],
            "4": [
                "|   |",
                "|   |",
                "|___|",
                "    |",
            ],
            "5": [
                "____ ",
                "|    ",
                "|___|",
                "    |",
            ],
            "6": [
                " ___ ",
                "|    ",
                "|___|",
                "|___|",
            ],
            "7": [
                "____ ",
                "   / ",
                "  /  ",
                " /   ",
            ],
            "8": [
                " ___ ",
                "|   |",
                "|___|",
                "|   |",
            ],
            "9": [
                " ___ ",
                "|   |",
                "|___|",
                " ___|",
            ],
        }
        result = chars.get(char)
        if result is None:
            return ["?" * self.char_width] * self.char_height
        return [row.ljust(self.char_width) for row in result]
