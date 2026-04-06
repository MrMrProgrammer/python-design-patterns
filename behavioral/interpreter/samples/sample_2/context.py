import re


class ConfigurationContext:
    def __init__(self) -> None:
        self.settings = {}

    def set(self, key, value):
        if re.fullmatch("^[+-]?([0-9]+([.][0-9]*)?|[.][0-9]+)$", value):
            self.settings[key] = float(value)
        else:
            self.settings[key] = value

    def enable(self, key):
        self.settings[key] = True

    def disable(self, key):
        self.settings[key] = False

    def __str__(self) -> str:
        return str(self.settings)
