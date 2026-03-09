from typing import NamedTuple


class Order(NamedTuple):
    id: int
    customer: str
    total_price: int
