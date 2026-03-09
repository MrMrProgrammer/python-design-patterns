from .abstractions import PaymentGateway, PaymentGatewayFactory
from .gateways import SepPaymentGateway, ZarinpalPaymentGateway


class ZarinpalPaymentGatewayFactory(PaymentGatewayFactory):
    def create_payment_gateway(self) -> PaymentGateway:
        return ZarinpalPaymentGateway()


class SepPaymentGatewayFactory(PaymentGatewayFactory):
    def create_payment_gateway(self) -> PaymentGateway:
        return SepPaymentGateway()


def get_payment_gateway_factory(gateway_name: str) -> PaymentGatewayFactory:
    gateways = {
        "zarinpal": ZarinpalPaymentGatewayFactory,
        "sep": SepPaymentGatewayFactory
    }

    if gateway_name in gateways:
        return gateways[gateway_name]()

    raise ValueError(f"Gateway {gateway_name} dose not exist")
