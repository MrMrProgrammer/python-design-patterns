from abc import ABC, abstractmethod

# region abstract components


class Button(ABC):
    @abstractmethod
    def handle_click(self, *args, **kwargs):
        raise NotImplementedError


class TextField(ABC):
    @abstractmethod
    def display(self, *args, **kwargs):
        raise NotImplementedError


# endregion

# region operation system concrete components


class WindowsButton(Button):
    def handle_click(self, *args, **kwargs):
        print("Windows button clicked")


class WindowsTextField(TextField):
    def display(self, *args, **kwargs):
        print("Windows text field displayed")


class MacButton(Button):
    def handle_click(self, *args, **kwargs):
        print("Mac button clicked")


class MacTextField(TextField):
    def display(self, *args, **kwargs):
        print("Mac text field displayed")


# endregion

# region GUI factory


class GUIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        raise NotImplementedError

    @abstractmethod
    def create_text_field(self) -> TextField:
        raise NotImplementedError


# endregion

# region operation system components factories


class WindowsGUIFactory(GUIFactory):
    def create_button(self) -> Button:
        return WindowsButton()

    def create_text_field(self) -> TextField:
        return WindowsTextField()


class MacGUIFactory(GUIFactory):
    def create_button(self) -> Button:
        return MacButton()

    def create_text_field(self) -> TextField:
        return MacTextField()


# endregion

# region Client Code


def get_factory_from_user() -> GUIFactory:
    platform = input("Enter your platform: ")

    gui_factories = {
        "windows": WindowsGUIFactory,
        "mac": MacGUIFactory
    }

    if platform in gui_factories:
        return gui_factories[platform]()

    raise ValueError("You should enter 'windows' or 'mac'")


# endregion

# region main

if __name__ == "__main__":
    factory = get_factory_from_user()
    button = factory.create_button()
    text_field = factory.create_text_field()

    button.handle_click()
    text_field.display()

# endregion
