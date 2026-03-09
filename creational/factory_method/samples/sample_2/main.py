import random

from creational.factory_method.samples.sample_2.abstractions import \
    PaymentGateway
from creational.factory_method.samples.sample_2.factories import \
    get_payment_gateway_factory
from creational.factory_method.samples.sample_2.order_model import Order


def get_payment_gateway() -> PaymentGateway:
    gateway_name = input("Please enter your desired payment gateway: ")
    factory = get_payment_gateway_factory(gateway_name=gateway_name)
    return factory.create_payment_gateway()


def get_customer_order() -> Order:
    customer_name = input("Please enter your customer\'s name: ")
    total_price = int(input("Please enter your total price: "))

    return Order(
        id=random.randint(1, 10000),
        customer=customer_name,
        total_price=total_price
    )


if __name__ == "__main__":
    order = get_customer_order()
    gateway = get_payment_gateway()
    gateway.start_payment(order=order)
    gateway.cancel_payment(order=order)
    gateway.payment_callback(order_id=order.id)
