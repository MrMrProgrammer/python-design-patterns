from typing import List


# Memento
class Memento:
    def __init__(self, state: str) -> None:
        self._state = state

    @property
    def state(self):
        return self._state

    def __str__(self) -> str:
        return repr(self)

    def __repr__(self) -> str:
        return f"<Memento state='{self._state}' />"


# Originator
class TextEditor:
    def __init__(self) -> None:
        self._content = ""

    def write(self, text: str):
        self._content += text

    def save(self) -> Memento:
        return Memento(state=self._content)

    def restore(self, memento: Memento):
        if memento:
            self._content = memento.state


class CareTaker:
    def __init__(self, editor: TextEditor) -> None:
        self._editor = editor
        self._history: List[Memento] = []
        self.save_state()

    def save_state(self):
        self._history.append(self._editor.save())

    def undo(self):
        if not self._history:
            return

        self._editor.restore(self._history.pop())

    def show_history(self):
        print(self._history)


if __name__ == "__main__":
    editor = TextEditor()
    caretaker = CareTaker(editor=editor)

    editor.write(text="Hello ")
    caretaker.save_state()
    caretaker.show_history()

    print(f"----------------- {editor._content} -----------------")

    editor.write(text="World!")
    caretaker.show_history()

    print(f"----------------- {editor._content} -----------------")

    caretaker.undo()
    caretaker.show_history()

    print(f"----------------- {editor._content} -----------------")

    caretaker.undo()
    caretaker.show_history()

    print(f"----------------- {editor._content} -----------------")

    caretaker.save_state()
