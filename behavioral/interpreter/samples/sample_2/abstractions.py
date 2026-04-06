from abc import ABC, abstractmethod

from .context import ConfigurationContext


class Expression(ABC):
    @abstractmethod
    def interpret(self, context: ConfigurationContext):
        raise NotImplementedError
