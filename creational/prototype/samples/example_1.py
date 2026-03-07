import copy
from abc import ABC, abstractmethod
from dataclasses import dataclass
from itertools import product
from typing import Dict, List
from uuid import uuid4


class Prototype(ABC):
    @abstractmethod
    def clone(self, *atgs, **kwargs) -> "Prototype":
        raise NotImplementedError


@dataclass
class ProductPrototype(Prototype):
    product_id: str
    name: str
    description: str
    base_price: float
    category: str
    attributes: Dict[str, str]
    inventory: int
    images: List[str]
    sku: str = None
    variation_id: str = None

    def clone(self, *atgs, **kwargs) -> Prototype:
        clone = copy.deepcopy(self)
        # clone.variation_id = f"{self.product_id}-{len(self.attributes) + 1}"
        clone.variation_id = f"{uuid4()}"

        for attr, value in kwargs.items():
            if attr in clone.attributes:
                clone.attributes[attr] = value
            else:
                clone.attributes[attr] = str(value)

        variation_str = "-".join(
            [f"{k[:3]}{v[3:]}" for k, v in clone.attributes.items()]
        )
        clone.sku = f"{self.product_id[:8]}-{variation_str}"
        return clone

    def __str__(self):
        attrs = ", ".join(f"{k}: {v}" for k, v in self.attributes.items())
        return (
            f"{self.name} ({self.sku})\n"
            f"Price: {self.base_price:.2f}\n"
            f"Attributes: {attrs}\n"
            f"Inventory: {self.inventory}\n"
            f"Variation_id: {self.variation_id}"
        )


class ProductCatalog:
    def __init__(self):
        self._prototypes: Dict[str, ProductPrototype] = {}

    def add_prototype(self, prototype: "ProductPrototype"):
        self._prototypes[prototype.product_id] = prototype

    def create_variation(self, product_id: str, **variation):
        if product_id not in self._prototypes:
            raise ValueError(f"Product {product_id} not found in catalog")
        return self._prototypes[product_id].clone(**variation)

    def create_variation_set(
        self,
        product_id: str,
        variation_attrs: Dict[str, List]
    ) -> List["Prototype"]:
        variations = []
        base_product = self._prototypes[product_id]

        attrs_names = list(variation_attrs.keys())
        attrs_values = list(variation_attrs.values())

        for combination in product(*attrs_values):
            variation = {
                attrs_names[i]: val for i,
                val in enumerate(combination)
            }
            variations.append(base_product.clone(**variation))

        return variations


if __name__ == "__main__":
    catalog = ProductCatalog()

    catalog.add_prototype(ProductPrototype(
        product_id="IPHONE13-001",
        name="Iphone 13",
        description="this is iphone",
        base_price=100,
        category="phone",
        attributes={"color": "red", "part_number": "zaa"},
        inventory=100,
        images=["iphone.png"]
    ))

    # colors = ["red", "green", "white", "black"]
    # for color in colors:
    #     new_iphone = catalog.create_variation(
    #         product_id="IPHONE13-001",
    #         color=color,
    #         part_number="ch"
    #     )
    #     print(new_iphone)
    #     print("-----------------------")

    part_number_variations = catalog.create_variation_set(
        "IPHONE13-001",
        {
            "color": ["red", "green", "white", "black"],
            "part_number": ["zaa", "ch"]
        }
    )

    for part_number_variation in part_number_variations:
        print(part_number_variation)
        print("-----------------------")
