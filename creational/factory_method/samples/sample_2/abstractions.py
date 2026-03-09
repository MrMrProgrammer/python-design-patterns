from abc import ABC, abstractmethod

from .order_model import Order


class PaymentGateway(ABC):
    @abstractmethod
    def start_payment(self, order: Order):
        raise NotImplementedError

    @abstractmethod
    def cancel_payment(self, order: Order):
        raise NotImplementedError

    @abstractmethod
    def payment_callback(self, order_id: int):
        raise NotImplementedError


class PaymentGatewayFactory(ABC):
    @abstractmethod
    def create_payment_gateway(self) -> PaymentGateway:
        raise NotImplementedError
