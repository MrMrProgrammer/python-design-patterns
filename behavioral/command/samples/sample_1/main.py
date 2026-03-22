from behavioral.command.samples.sample_1 import commands
from behavioral.command.samples.sample_1.invoker import TextEditorInvoker
from behavioral.command.samples.sample_1.text_editor import TextEditor

if __name__ == "__main__":
    editor = TextEditor(text="Hello World")
    print(editor)

    client = TextEditorInvoker()

    # cut commnd
    cut_command = commands.CutCommand(editor=editor, start=5, end=11)

    print("---- call cut command ----")
    client.store_and_execute(cut_command)
    print(editor)

    print("---- call paste command ----")
    paste_command = commands.PasteCommand(editor, offset=0)
    client.store_and_execute(paste_command)
    print(editor)

    print("---- undo first command ----")
    client.undo_last_command()
    print(editor)

    print("---- undo second command ----")
    client.undo_last_command()
    print(editor)
