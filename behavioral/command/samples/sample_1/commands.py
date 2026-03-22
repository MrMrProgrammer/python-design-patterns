from abc import ABC, abstractmethod

from .text_editor import TextEditor


class TextEditorCommand(ABC):
    def __init__(self, editor: TextEditor):
        self.editor = editor
        self.previous_state = self.editor.text

    @abstractmethod
    def execute(self):
        raise NotImplementedError

    @abstractmethod
    def undo(self):
        raise NotImplementedError


class CutCommand(TextEditorCommand):
    def __init__(self, editor: TextEditor, start=0, end=0):
        super().__init__(editor)
        self.start = start
        self.end = end

    def execute(self):
        self.editor.cut(self.start, self.end)

    def undo(self):
        self.editor.clear_clipboard()
        self.editor.text = self.previous_state


class PasteCommand(TextEditorCommand):
    def __init__(self, editor: TextEditor, offset=0):
        super().__init__(editor)
        self.offset = offset

    def execute(self):
        self.editor.paste(self.offset)

    def undo(self):
        self.editor.clear_clipboard()
        self.editor.text = self.previous_state
