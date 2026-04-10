# region Base component

class Coffee:
    def cost(self):
        return 5

    def description(self):
        return "Simple coffee"


# endregion

# region decorator

class CoffeeDecorator(Coffee):
    def __init__(self, coffe: Coffee):
        self._coffee = coffe

    def cost(self):
        return self._coffee.cost()

    def description(self):
        return self._coffee.description()


# endregion


# region concrete decorators

class Milk(CoffeeDecorator):
    def cost(self):
        return self._coffee.cost() + 2

    def description(self):
        return self._coffee.description() + ', milk'


class Sugar(CoffeeDecorator):
    def cost(self):
        return self._coffee.cost() + 3

    def description(self):
        return self._coffee.description() + ', sugar'


class WhippedCream(CoffeeDecorator):
    def cost(self):
        return self._coffee.cost() + 4

    def description(self):
        return self._coffee.description() + ', whipped cream'


# endregion

# region client

if __name__ == '__main__':
    simple_coffee = Coffee()
    print(f'{simple_coffee.description()}: ${simple_coffee.cost()}')

    coffee_with_milk = Milk(simple_coffee)
    print(f'{coffee_with_milk.description()}: ${coffee_with_milk.cost()}')

    coffee_with_milk_and_sugar = Sugar(coffee_with_milk)
    print(
        f'{coffee_with_milk_and_sugar.description()}: '
        f'${coffee_with_milk_and_sugar.cost()}'
    )

# endregion
