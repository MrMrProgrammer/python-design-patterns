from abc import ABC, abstractmethod

# region product


class Enemy:
    def __init__(self):
        self.type = ""
        self.health = 0
        self.attack_power = 0
        self.armor = 0
        self.special_abilities = []

    def __str__(self) -> str:
        return (
            f"Enemy(type={self.type}, health={self.health}, "
            f"attack_power={self.attack_power}, armor={self.armor}, "
            f"special_abilities={self.special_abilities}"
        )


# endregion

# region builder

class EnemyBuilder(ABC):

    @abstractmethod
    def set_type(self, enemy_type: str) -> "EnemyBuilder":
        raise NotImplementedError

    @abstractmethod
    def set_health(self, enemy_health: int) -> "EnemyBuilder":
        raise NotImplementedError

    @abstractmethod
    def set_attack_power(self, enemy_attack_power: int) -> "EnemyBuilder":
        raise NotImplementedError

    @abstractmethod
    def set_armor(self, enemy_armor: int) -> "EnemyBuilder":
        raise NotImplementedError

    @abstractmethod
    def add_special_ability(
        self,
        enemy_special_ability: str
    ) -> "EnemyBuilder":
        raise NotImplementedError

    @abstractmethod
    def build(self) -> Enemy:
        raise NotImplementedError

# endregion

# region concrete builder


class ConcreteEnemyBuilder(EnemyBuilder):

    def __init__(self):
        self.enemy = Enemy()

    def set_type(self, enemy_type: str) -> "EnemyBuilder":
        self.enemy.type = enemy_type
        return self

    def set_health(self, enemy_health: int) -> "EnemyBuilder":
        self.enemy.health = enemy_health
        return self

    def set_attack_power(self, enemy_attack_power: int) -> "EnemyBuilder":
        self.enemy.attack_power = enemy_attack_power
        return self

    def set_armor(self, enemy_armor: int) -> "EnemyBuilder":
        self.enemy.armor = enemy_armor
        return self

    def add_special_ability(
        self,
        enemy_special_ability: str
    ) -> "EnemyBuilder":
        if enemy_special_ability not in self.enemy.special_abilities:
            self.enemy.special_abilities.append(enemy_special_ability)
        return self

    def build(self) -> Enemy:
        return self.enemy


# endregion

# region director

class EnemyDirector:

    def __init__(self, builder: EnemyBuilder):
        self.builder = builder

    def construct_zombie(self) -> "Enemy":
        return (
            self.builder
            .set_type("Zombie")
            .set_health(50)
            .set_attack_power(5)
            .set_armor(1)
            .build()
        )

    def construct_warrior(self) -> "Enemy":
        return (
            self.builder
            .set_type("Warrior")
            .set_health(30)
            .set_attack_power(20)
            .set_armor(5)
            .add_special_ability("Special Shield")
            .build()
        )

# endregion

# region client


if __name__ == "__main__":
    builder = ConcreteEnemyBuilder()
    director = EnemyDirector(builder)

    zombie = director.construct_zombie()
    print(zombie)

    warrior = director.construct_warrior()
    print(warrior)


# endregion
