class WrittenText:
    def __init__(self, text: str):
        self._text = text

    def render(self):
        return self._text


class ItalicWrapper(WrittenText):
    def __init__(self, wrapped: WrittenText):
        self._wrapped = wrapped

    def render(self):
        return f'<i>{self._wrapped.render()}</i>'


class BoldWrapper(WrittenText):
    def __init__(self, wrapped: WrittenText):
        self._wrapped = wrapped

    def render(self):
        return f'<b>{self._wrapped.render()}</b>'


class UnderlineWrapper(WrittenText):
    def __init__(self, wrapped: WrittenText):
        self._wrapped = wrapped

    def render(self):
        return f'<u>{self._wrapped.render()}</u>'


if __name__ == '__main__':
    my_text = WrittenText('Toplearn')
    print(my_text.render())

    italic_version = ItalicWrapper(my_text)
    print(italic_version.render())

    bold_italic_version = BoldWrapper(ItalicWrapper(WrittenText('Toplearn')))
    print(bold_italic_version.render())

    underline_bold_italic_version = UnderlineWrapper(
        BoldWrapper(
            ItalicWrapper(
                WrittenText('Toplearn')
            )
        )
    )
    print(underline_bold_italic_version.render())
