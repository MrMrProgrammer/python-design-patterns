from .abstractions import Expression
from .context import ConfigurationContext


class SetCommand(Expression):
    def __init__(self, key, value) -> None:
        self.key = key
        self.value = value

    def interpret(self, context: ConfigurationContext):
        context.set(key=self.key, value=self.value)


class EnableCommand(Expression):
    def __init__(self, key) -> None:
        self.key = key

    def interpret(self, context: ConfigurationContext):
        context.enable(key=self.key)


class DisableCommand(Expression):
    def __init__(self, key) -> None:
        self.key = key

    def interpret(self, context: ConfigurationContext):
        context.disable(key=self.key)
