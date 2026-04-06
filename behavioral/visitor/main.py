from abc import ABC, abstractmethod
from typing import Any

# region element


class Shape(ABC):
    @abstractmethod
    def accept(self, visitor: "ShapeVisitor"):
        raise NotImplementedError


# endregion

# region concrete element


class Circle(Shape):
    def __init__(self, radius: float) -> None:
        self.radius = radius

    def accept(self, visitor: "ShapeVisitor"):
        return visitor.visit_circle(self)


class Rectangle(Shape):
    def __init__(self, width: float, height: float) -> None:
        self.width = width
        self.height = height

    def accept(self, visitor: "ShapeVisitor"):
        return visitor.visit_rectangle(self)


# endregion

# region visitor


class ShapeVisitor(ABC):
    @abstractmethod
    def visit_circle(self, circle: Circle) -> Any:
        raise NotImplementedError

    @abstractmethod
    def visit_rectangle(self, rectangle: Rectangle) -> Any:
        raise NotImplementedError


# endregion

# region concrete visitors


class AreaCalculationVisitor(ShapeVisitor):
    def visit_circle(self, circle: Circle):
        return circle.radius * circle.radius * 3.14

    def visit_rectangle(self, rectangle: Rectangle) -> Any:
        return rectangle.width * rectangle.height


class PerimeterCalculationVisitor(ShapeVisitor):
    def visit_circle(self, circle: Circle) -> Any:
        return 2 * 3.14 * circle.radius

    def visit_rectangle(self, rectangle: Rectangle) -> Any:
        return (rectangle.width + rectangle.height) * 2


# endregion

# region client code

if __name__ == "__main__":

    shape_1 = Circle(radius=4)
    # shape_1 = Rectangle(width=4, height=6)

    visitor_1 = AreaCalculationVisitor()
    # visitor_1 = PerimeterCalculationVisitor()

    print(f"calculate result : {shape_1.accept(visitor_1)}")

# endregion
