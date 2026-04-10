from abc import ABC, abstractmethod

# region component interface


class Graphic(ABC):
    @abstractmethod
    def render(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def move(self, x: int, y: int) -> None:
        raise NotImplementedError


# endregion

# region Leaf classes


class Circle(Graphic):
    def __init__(self, x: int, y: int, radius: int) -> None:
        self.x = x
        self.y = y
        self.radius = radius

    def render(self) -> None:
        print(
            f"Rendering Circle at ({self.x}, {self.y}) "
            f"with radius {self.radius}"
        )

    def move(self, x: int, y: int) -> None:
        self.x += x
        self.y += y
        print(f'Circle moved to ({self.x}, {self.y})')


class Square(Graphic):
    def __init__(self, x: int, y: int, side: int) -> None:
        self.x = x
        self.y = y
        self.side = side

    def render(self) -> None:
        print(
            f'Rendering Square at ({self.x}, {self.y}) with side {self.side}'
        )

    def move(self, x: int, y: int) -> None:
        self.x += x
        self.y += y
        print(f'Square moved to ({self.x}, {self.y})')


# endregion

# region Composite classes


class Group(Graphic):
    def __init__(self, name: str) -> None:
        self.name = name
        self.graphics: list[Graphic] = []

    def add(self, graphic: Graphic) -> None:
        self.graphics.append(graphic)

    def remove(self, graphic: Graphic) -> None:
        self.graphics.remove(graphic)

    def render(self) -> None:
        print(f'\nRendering Group {self.name}')
        for graphic in self.graphics:
            graphic.render()

    def move(self, x: int, y: int) -> None:
        print(f'\nMoving Group {self.name} by ({x}, {y})')
        for graphic in self.graphics:
            graphic.move(x, y)


# endregion

# region client

if __name__ == '__main__':
    circle_1 = Circle(5, 5, 5)
    circle_2 = Circle(12, 8, 9)
    square_1 = Square(2, 6, 5)
    square_2 = Square(4, 7, 6)

    group_1 = Group('First Group')
    group_1.add(circle_1)
    group_1.add(circle_2)
    group_1.add(square_1)
    group_1.add(square_2)

    group_1.render()
    group_1.move(1, 2)

# endregion
