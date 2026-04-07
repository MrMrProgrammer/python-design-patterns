from typing import Callable


class Order:
    def __init__(
        self,
        price,
        discount_strategy: Callable[["Order"], float]
    ) -> None:
        self.price = price
        self.discount_strategy = discount_strategy

    def price_after_discount(self):
        if self.discount_strategy:
            discount = self.discount_strategy(self)
        else:
            discount = 0

        return self.price - discount

    def __str__(self) -> str:
        return (
            f"Price: {self.price}, price after"
            f" discount: {self.price_after_discount()}"
        )


def on_sale_discount(item: Order):
    return item.price * 0.25 + 20


def twenty_percent_discount(item: Order):
    return item.price * .2


if __name__ == "__main__":
    print("item with on_sale_discount strategy")
    order = Order(20_000, on_sale_discount)
    print(order)

    print("-------------------------")

    print("item with twenty_percent_discount strategy")
    order = Order(20_000, twenty_percent_discount)
    print(order)
