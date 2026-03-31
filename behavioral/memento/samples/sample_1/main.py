import copy
from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass()
class ConfigMemento:
    settings: Dict[str, Any]
    version: str


class ConfigurationManager:
    def __init__(self) -> None:
        self._settings = {
            "theme": "light",
            "font_size": 12,
            "auto_save": True,
            "language": "en"
        }
        self._version = "1.0.0"

    def update_settings(self, key: str, value: Any):
        if key not in self._settings:
            raise KeyError(f"Invalid settings key: {key}")

        self._settings[key] = value

    def create_memento(self) -> ConfigMemento:
        return ConfigMemento(
            settings=copy.deepcopy(self._settings),
            version=self._version
        )

    def restore_from_memento(self, memento: ConfigMemento):
        self._settings = copy.deepcopy(memento.settings)
        self._version = memento.version

    def display_config(self):
        for key, value in self._settings.items():
            print(f"{key}: {value}")

        print("====================================")


class ConfigHistory:
    def __init__(self, manager: ConfigurationManager):
        self._history: List[ConfigMemento] = []
        self._redo_stack: List[ConfigMemento] = []
        self._max_states = 10
        self._manager = manager

    def save_state(self, memento: ConfigMemento) -> None:
        if len(self._history) >= self._max_states:
            self._history.pop(0)

        self._history.append(memento)
        self._redo_stack.clear()

    def undo(self) -> None:
        if not self._history:
            raise ValueError("There is no history")

        current_state = self._history.pop()
        self._redo_stack.append(current_state)

        if not self._history:
            self._manager.restore_from_memento(current_state)

        else:
            self._manager.restore_from_memento(self._history[-1])

    def redo(self) -> None:
        if not self._redo_stack:
            raise ValueError("There is no item in redo_stack")

        next_state = self._redo_stack.pop()
        self._history.append(next_state)
        self._manager.restore_from_memento(next_state)

    def get_current_state(self) -> ConfigMemento:
        if not self._history:
            raise ValueError("There is no history")

        return self._history[-1]

    def display_config(self):
        self._manager.display_config()


if __name__ == "__main__":
    config_manager = ConfigurationManager()
    history = ConfigHistory(config_manager)

    # initial state
    history.save_state(config_manager.create_memento())
    history.display_config()

    config_manager.update_settings("theme", "dark")
    config_manager.update_settings("font_size", "20")

    history.save_state(config_manager.create_memento())
    history.display_config()

    # change other settings
    config_manager.update_settings("auto_save", False)
    config_manager.update_settings("language", "fa")

    history.save_state(config_manager.create_memento())
    history.display_config()

    # first undo operation
    print("--------- undo last operation ---------")
    history.undo()
    history.display_config()

    # second undo operation
    print("--------- undo last operation ---------")
    history.undo()
    history.display_config()

    print("--------- redo last operation ---------")
    history.redo()
    history.display_config()
