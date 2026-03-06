import copy
from abc import ABC, abstractmethod
from uuid import uuid4


class Prototype(ABC):
    @abstractmethod
    def clone(self, *args, **kwargs) -> "Prototype":
        raise NotImplementedError


class EnemyPrototype(Prototype):
    def __init__(self, name: str, health: int, attack_power: int):
        print("new instance of enemy prototype has been created")
        self.id = uuid4()
        self.name = name
        self.health = health
        self.attack_power = attack_power

    def clone(self, *args, **kwargs) -> "EnemyPrototype":
        copy_enemy = copy.deepcopy(self)
        # copy_enemy.name = kwargs.get("name")
        for key, value in kwargs.items():
            setattr(copy_enemy, key, value)
        return copy_enemy

    def __str__(self):
        return (
            f"<EnemyPrototype {self.id=}, {self.name=}, {self.health=}, "
            f"{self.attack_power=}"
        )


enemy = EnemyPrototype("Zombie", 40, 2)
new_enemy = enemy.clone(name="Zombie 2")

print(id(enemy), id(new_enemy))
print(enemy)
print(new_enemy)
print(enemy is new_enemy)
