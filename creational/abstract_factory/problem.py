from abc import ABC, abstractmethod


class Button(ABC):
    @abstractmethod
    def handle_click(self):
        raise NotImplementedError


class TextField(ABC):
    @abstractmethod
    def display(self):
        raise NotImplementedError


class WindowsButton(Button):
    def handle_click(self):
        print("Windows button clicked")


class WindowsTextField(TextField):
    def display(self):
        print("Windows text field displayed")


class MacButton(Button):
    def handle_click(self):
        print("Mac button clicked")


class MacTextField(TextField):
    def display(self):
        print("Mac text field displayed")


def main():
    platform = input("Enter platform name: ")

    if platform == "Windows":
        button = WindowsButton()
        text_field = WindowsTextField()

    elif platform == "Mac":
        button = MacButton()
        text_field = MacTextField()

    else:
        raise RuntimeError(f"Platform {platform} not supported")

    button.handle_click()
    text_field.display()


if __name__ == "__main__":
    main()
