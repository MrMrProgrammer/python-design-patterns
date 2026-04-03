from abc import ABC, abstractmethod
from typing import Any

# region abstract expression


class Expression(ABC):
    @abstractmethod
    def interpret(self, value: Any):
        raise NotImplementedError


# endregion

# region terminal expression


class Number(Expression):
    def __init__(self, value) -> None:
        self.value = value

    def interpret(self, value: Any):
        return self.value


# endregion

# region non-terminal expression


class Add(Expression):
    def __init__(self, left: Number, right: Number):
        self.left = left
        self.right = right

    def interpret(self, context: Any):
        return self.left.interpret(context) + self.right.interpret(context)


class Subtract(Expression):
    def __init__(self, left: Number, right: Number):
        self.left = left
        self.right = right

    def interpret(self, context: Any):
        return self.left.interpret(context) - self.right.interpret(context)


# endregion

# region client code

if __name__ == "__main__":

    # ( 5 + 3 ) - 4
    # expression = Subtract(
    #     Add(Number(5), Number(3)),
    #     Number(4)
    # )

    expression = Add(
        Subtract(Number(5), Number(3)),
        Add(Number(10), Number(11))
    )

    ctx = {}
    result = expression.interpret(ctx)
    print(f"result: {result}")

# endregion
