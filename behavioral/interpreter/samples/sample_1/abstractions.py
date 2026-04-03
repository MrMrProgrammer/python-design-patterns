from abc import ABC, abstractmethod

from .context import DbContext


class Expression(ABC):
    @abstractmethod
    def interpret(self, context: DbContext):
        raise NotImplementedError
