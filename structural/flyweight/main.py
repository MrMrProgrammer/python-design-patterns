import random
from dataclasses import dataclass
from typing import Dict


@dataclass
class TreeType:
    name: str
    texture: str
    model: str
    wind_sound: str

    def display(self, x: int, y: int, health: int):
        print(
            f'Rendering {self.name} tree at ({x}, {y}) with {health}% health'
        )
        print(f' - Texture: {self.texture}')
        print(f' - Model: {self.model}')
        if health > 70:
            print(f' - Sound: {self.wind_sound}')


class TreeTypeFactory:
    _tree_types: Dict[str, TreeType] = {}

    @classmethod
    def get_tree_type(
        cls,
        name: str,
        texture: str,
        model: str,
        wind_sound: str
    ) -> TreeType:
        key = f'{name}_{texture}_{model}'

        if key not in cls._tree_types:
            cls._tree_types[key] = TreeType(name, texture, model, wind_sound)
            print(f'Created new tree type {key}')
        else:
            print(f'Reusing existing tree type {key}')

        return cls._tree_types[key]

    @classmethod
    def total_types_created(cls) -> int:
        return len(cls._tree_types)


@dataclass
class Tree:
    x: int
    y: int
    health: int
    tree_type: TreeType

    def display(self):
        self.tree_type.display(self.x, self.y, self.health)


class Forest:
    def __init__(self):
        self.trees = []

    def plant_tree(
        self,
        x: int,
        y: int,
        health: int,
        name: str,
        texture: str,
        model: str,
        wind_sound: str
    ):
        tree_type = TreeTypeFactory.get_tree_type(
            name,
            texture,
            model,
            wind_sound
        )
        self.trees.append(Tree(x, y, health, tree_type))

    def plant_random_trees(self, count: int):
        tree_specs = [
            (
                'Tree 1',
                'tree_1_texture.jpg',
                'tree_1_model.obj',
                'tree_1_wind.mp3'
            ),
            (
                'Tree 2',
                'tree_2_texture.jpg',
                'tree_2_model.obj',
                'tree_2_wind.mp3'
            ),
            (
                'Tree 3',
                'tree_3_texture.jpg',
                'tree_3_model.obj',
                'tree_3_wind.mp3'
            ),
            (
                'Tree 4',
                'tree_4_texture.jpg',
                'tree_4_model.obj',
                'tree_4_wind.mp3'
            ),
            (
                'Tree 5',
                'tree_5_texture.jpg',
                'tree_5_model.obj',
                'tree_5_wind.mp3'
            ),
            (
                'Tree 6',
                'tree_6_texture.jpg',
                'tree_6_model.obj',
                'tree_6_wind.mp3'
            ),
        ]

        for _ in range(count):
            x, y = random.randint(0, 1000), random.randint(0, 1000)
            health = random.randint(10, 100)
            spec = random.choice(tree_specs)
            self.plant_tree(x, y, health, *spec)

    def display_forest(self):
        for tree in self.trees[:5]:
            tree.display()

        print('... and many more trees ...')


if __name__ == '__main__':
    print('Creating a forest with flyweight pattern')
    forest = Forest()
    forest.plant_random_trees(3000)

    print(f'\nTotal trees planted: {len(forest.trees)}')
    print(
        f'Unique tree types created: {TreeTypeFactory.total_types_created()}'
    )

    without_flyweight = len(forest.trees) * 4 * 50 + len(forest.trees) * 3 * 4
    with_flyweight = TreeTypeFactory.total_types_created() * 200 + len(
        forest.trees
    ) * 3 * 4

    print(f'\n Estimated memory without flyweight: ~{without_flyweight} bytes')
    print(f'Estimated memory with flyweight: ~{with_flyweight} bytes')

    print(
        f'Memory saved: {(
            without_flyweight - with_flyweight
        ) / without_flyweight * 100:.2f}%'
    )
