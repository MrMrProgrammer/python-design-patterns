from typing import List

from .commands import TextEditorCommand


class TextEditorInvoker:
    def __init__(self):
        self.history: List[TextEditorCommand] = []

    def store_and_execute(self, command: TextEditorCommand):
        command.execute()
        self.history.append(command)

    def undo_last_command(self):
        if self.history:
            self.history.pop().undo()
