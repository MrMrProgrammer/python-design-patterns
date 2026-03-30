from abc import ABC, abstractmethod
from typing import Any, List

# region mediator interface


class Mediator(ABC):
    @abstractmethod
    def notify(self, message: str, sender: Any):
        raise NotImplementedError

    @abstractmethod
    def add_component(self, component: "Component"):
        raise NotImplementedError


# endregion


# region components


class Component:
    def __init__(self, mediator: Mediator, name: str) -> None:
        self.name = name
        self._mediator = mediator

        mediator.add_component(self)

    def __repr__(self) -> str:
        return f"<Component name={self.name} />"

    def __str__(self) -> str:
        return repr(self)

    def send(self, message: str) -> None:
        self._mediator.notify(message=message, sender=self)

    def receive(self, message: str) -> None:
        print(f"{self} received {message}")


# endregion


# region concrete mediator


class ConcreteMediator(Mediator):
    def __init__(self):
        self._components: List[Component] = []

    def add_component(self, component: Component):
        if component not in self._components:
            self._components.append(component)

    def notify(self, message: str, sender: Any):
        for component in self._components:
            if component != sender:
                component.receive(message=message)


# endregion

# region client

if __name__ == "__main__":

    # mediator object
    mediator = ConcreteMediator()

    # components
    component_1 = Component(mediator=mediator, name="Component 1")
    component_2 = Component(mediator=mediator, name="Component 2")
    component_3 = Component(mediator=mediator, name="Component 3")

    # send message
    component_1.send(message="this is component 1 message")
    print("------------------------------------")
    component_3.send(message="this is component 3 message")

# endregion
