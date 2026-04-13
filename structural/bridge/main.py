from abc import ABC, abstractmethod

# region define abstraction ( abstract class )


class Abstraction(ABC):
    def __init__(self, implementation: 'Implementation'):
        self.implementation = implementation

    @abstractmethod
    def perform_action(self):
        raise NotImplementedError


# endregion

# region define implementation ( abstract class )

class Implementation(ABC):
    @abstractmethod
    def action_implementation(self):
        raise NotImplementedError


# endregion

# region concrete implementations

class ConcreteImplementationA(Implementation):
    def action_implementation(self):
        return 'Action performed by Implementation A'


class ConcreteImplementationB(Implementation):
    def action_implementation(self):
        return 'Action performed by Implementation B'


# endregion

# region refined abstraction


class RefinedAbstraction(Abstraction):
    def perform_action(self):
        return self.implementation.action_implementation()


# endregion

# region client

if __name__ == '__main__':
    refined_abstraction_a = RefinedAbstraction(ConcreteImplementationA())
    refined_abstraction_b = RefinedAbstraction(ConcreteImplementationB())

    print(refined_abstraction_a.perform_action())
    print(refined_abstraction_b.perform_action())

# endregion
