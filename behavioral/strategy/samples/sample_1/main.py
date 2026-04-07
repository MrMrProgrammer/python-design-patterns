import uuid
from abc import ABC, abstractmethod
from collections import namedtuple

PaymentStrategyResult = namedtuple("PaymentStrategyResult", ["amount", "fee"])

# region strategy interface


class PaymentStrategy(ABC):
    @abstractmethod
    def pay(self, amount: float) -> PaymentStrategyResult:
        raise NotImplementedError


# endregion

# region concrete strategies


class CreditCardPayment(PaymentStrategy):
    def __init__(self, card_number: str, cvv: str) -> None:
        self.card_number = card_number
        self.cvv = cvv

    def pay(self, amount: float) -> PaymentStrategyResult:
        print(
            f"Processing credit card payment of ${amount:.2f} for "
            f"{self.card_number}"
        )
        return PaymentStrategyResult(amount, amount * 0.02)


class PaypalPayment(PaymentStrategy):
    def __init__(self, email: str) -> None:
        self.email = email

    def pay(self, amount: float) -> PaymentStrategyResult:
        print(f"Processing paypal payment of ${amount:.2f} for {self.email}")
        return PaymentStrategyResult(amount, amount * 0.01)


class CryptoPayment(PaymentStrategy):
    def __init__(self, wallet_address: str) -> None:
        self.wallet_address = wallet_address

    def pay(self, amount: float) -> PaymentStrategyResult:
        print(
            f"Processing crypto payment of ${amount:.2f} for "
            f"{self.wallet_address}"
        )
        return PaymentStrategyResult(amount, amount * 0.01)


# endregion

# region context


class PaymentProcessor:
    def __init__(self, strategy: PaymentStrategy = None):
        self._strategy = strategy

    @property
    def strategy(self):
        return self._strategy

    @strategy.setter
    def strategy(self, value):
        self._strategy = value

    def process_payment(self, amount: float) -> PaymentStrategyResult:
        if self.strategy is None:
            raise ValueError("Strategy is not set")

        return self.strategy.pay(amount)


# endregion

# region client


if __name__ == "__main__":
    processor = PaymentProcessor()

    # credit card
    processor.strategy = CreditCardPayment(
        card_number="1234-5678-1234-5678", cvv="1234"
    )
    result = processor.process_payment(100)
    print(f"Payment result: {result._asdict()}")

    # paypal
    processor.strategy = PaypalPayment(email="test@test.com")
    result = processor.process_payment(100)
    print(f"Payment result: {result._asdict()}")

    # crypto
    processor.strategy = CryptoPayment(wallet_address=str(uuid.uuid4()))
    result = processor.process_payment(100)
    print(f"Payment result: {result._asdict()}")


# endregion
