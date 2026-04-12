from dataclasses import dataclass
from typing import Dict, List


@dataclass
class CharacterStyle:
    font_name: str
    font_size: int
    is_bold: bool
    is_italic: bool
    color: str

    def apply_style(self, char: str):
        weight = 'bold' if self.is_bold else 'normal'
        style = 'italic' if self.is_italic else 'normal'

        return (
            f'[{char}: {self.font_name} {self.font_size}px, '
            f'{weight} {style}, {self.color}]'
        )


class StyleFactory:
    _styles: Dict[str, CharacterStyle] = {}

    @classmethod
    def get_style(
        cls,
        font_name: str,
        font_size: int,
        is_bold: bool,
        is_italic: bool,
        color: str
    ) -> CharacterStyle:
        key = f'{font_name}-{font_size}-{is_bold}-{is_italic}-{color}'

        if key not in cls._styles:
            cls._styles[key] = CharacterStyle(
                font_name,
                font_size,
                is_bold,
                is_italic,
                color
            )

        return cls._styles[key]

    @classmethod
    def total_types_created(cls) -> int:
        return len(cls._styles)


@dataclass
class FormattedCharacter:
    char: str
    style: CharacterStyle
    position: int

    def render(self):
        return self.style.apply_style(self.char)


class Document:
    def __init__(self):
        self.characters: List[FormattedCharacter] = []

    def add_character(
        self,
        char: str,
        font_name: str,
        font_size: int,
        is_bold: bool,
        is_italic: bool,
        color: str,
        position: int
    ):
        style = StyleFactory.get_style(
            font_name,
            font_size,
            is_bold,
            is_italic,
            color
        )
        self.characters.append(FormattedCharacter(char, style, position))

    def render(self):
        sorted_characters = sorted(
            self.characters, key=lambda char: char.position
        )
        return '\n'.join(char.render() for char in sorted_characters)


if __name__ == '__main__':
    document = Document()
    document.add_character('H', 'Arial', 12, True, False, 'black', 0)
    document.add_character('e', 'Arial', 12, True, False, 'black', 1)
    document.add_character('l', 'Arial', 12, True, False, 'black', 2)
    document.add_character('l', 'Arial', 12, True, False, 'black', 3)
    document.add_character('o', 'Arial', 12, True, False, 'black', 4)
    document.add_character(' ', 'Arial', 12, True, False, 'black', 5)
    document.add_character('W', 'Arial', 16, True, False, 'white', 6)
    document.add_character('o', 'Arial', 16, True, False, 'black', 7)
    document.add_character('r', 'Arial', 16, True, False, 'black', 8)
    document.add_character('l', 'Arial', 16, True, False, 'black', 9)
    document.add_character('d', 'Arial', 16, True, False, 'black', 10)

    print(document.render())
    print(StyleFactory.total_types_created())
