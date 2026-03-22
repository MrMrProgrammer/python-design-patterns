class TextEditor:
    def __init__(self, text: str):
        self.text = text
        self.clip_board = ""

    def cut(self, start=0, end=0):
        self.clip_board = self.text[start:end]
        self.text = self.text[:start] + self.text[end:]

    def paste(self, offset=0):
        self.text = self.text[:offset] + self.clip_board + self.text[offset:]

    def clear_clipboard(self):
        self.clip_board = ""

    def length(self):
        return len(self.text)

    def __str__(self) -> str:
        return self.text
