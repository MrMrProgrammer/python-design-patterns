from abc import ABC, abstractmethod


class Component(ABC):
    @abstractmethod
    def show_details(self):
        raise NotImplementedError


class LeafElement(Component):
    def __init__(self, position: str) -> None:
        self.position = position

    def show_details(self):
        print("\t", end="")
        print(self.position)


class CompositeElement(Component):
    def __init__(self, position: str) -> None:
        self.position = position
        self.children: list[Component] = []

    def add(self, component: Component):
        self.children.append(component)

    def remove(self, component: Component):
        self.children.remove(component)

    def show_details(self):
        print(self.position)

        for child in self.children:
            print("\t", end="")
            child.show_details()


if __name__ == "__main__":
    top_level_menu = CompositeElement("main menu")

    sub_menu_1 = CompositeElement("sub menu 1")
    sub_menu_2 = CompositeElement("sub menu 2")

    sub_menu_11 = LeafElement("sub menu 11")
    sub_menu_12 = LeafElement("sub menu 12")

    sub_menu_21 = LeafElement("sub menu 21")
    sub_menu_22 = LeafElement("sub menu 22")

    sub_menu_1.add(sub_menu_11)
    sub_menu_1.add(sub_menu_12)
    sub_menu_2.add(sub_menu_21)
    sub_menu_2.add(sub_menu_22)

    top_level_menu.add(sub_menu_1)
    top_level_menu.add(sub_menu_2)

    top_level_menu.show_details()
