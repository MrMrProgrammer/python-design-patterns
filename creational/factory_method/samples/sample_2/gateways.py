from typing import Any

from .abstractions import PaymentGateway
from .order_model import Order


class ZarinpalPaymentGateway(PaymentGateway):
    def start_payment(self, order: Order) -> Any:
        print("Payment has been started via Zarinpal")

    def cancel_payment(self, order: Order) -> Any:
        print("Payment has been canceled via Zarinpal")

    def payment_callback(self, order_id: int) -> Any:
        print("Handle payment callback with Zarinpal")


class SepPaymentGateway(PaymentGateway):
    def start_payment(self, order: Order) -> Any:
        print("Payment has been started via Sep")

    def cancel_payment(self, order: Order) -> Any:
        print("Payment has been canceled via Sep")

    def payment_callback(self, order_id: int) -> Any:
        print("Handle payment callback with Sep")
