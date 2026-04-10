from abc import ABC, abstractmethod


class PaypalSDK:
    def make_payment(self, dollars: float) -> bool:
        print(f"Processing Paypal payment of ${dollars:.2f}")
        return True

    def issue_refund(self, dollars: float) -> bool:
        print(f"Issuing PayPal refund of ${dollars:.2f}")
        return True


class LegacyBankSystem:
    def initiate_transaction(
        self,
        transaction_type: str,
        amount: float,
        currency: str
    ) -> str:
        action = "PAYMENT" if transaction_type == "PAY" else "REFUND"
        print(f"{action} of {amount:.2f} {currency} via legacy bank system")
        return "SUCCESS"


class PaymentProcessor(ABC):
    @abstractmethod
    def process_payment(self, amount: float, currency: str) -> bool:
        pass

    @abstractmethod
    def refund_payment(self, amount: float, currency: str) -> bool:
        pass


class PaypalAdapter(PaymentProcessor):
    def __init__(self, paypal: PaypalSDK) -> None:
        self.paypal = paypal

    def process_payment(self, amount: float, currency: str) -> bool:
        if currency != "USD":
            amount = self._convert_currency(amount, currency, "USD")

        return self.paypal.make_payment(amount)

    def refund_payment(self, amount: float, currency: str) -> bool:
        if currency != "USD":
            amount = self._convert_currency(amount, currency, "USD")

        return self.paypal.issue_refund(amount)

    def _convert_currency(
        self,
        amount: float,
        from_curr: str,
        to_curr: str
    ) -> float:
        print(f"Converting {from_curr} to {to_curr}")
        rates = {"EUR": 0.85, "USD": 1.0}
        return amount * rates[to_curr] / rates[from_curr]


class LegacyBankSystemAdapter(PaymentProcessor):
    def __init__(self, bank: LegacyBankSystem) -> None:
        self.bank = bank

    def process_payment(self, amount: float, currency: str) -> bool:
        result = self.bank.initiate_transaction("PAY", amount, currency)
        return result == "SUCCESS"

    def refund_payment(self, amount: float, currency: str) -> bool:
        result = self.bank.initiate_transaction("REFUND", amount, currency)
        return result == "SUCCESS"


class ECommerceSystem:
    def __init__(self, payment_processor: PaymentProcessor) -> None:
        self.payment_processor = payment_processor

    def checkout(self, amount: float, currency: str) -> bool:
        print(f"\nProcessing checkout for {amount:.2f} {currency}")
        return self.payment_processor.process_payment(amount, currency)

    def process_refund(self, amount: float, currency: str) -> bool:
        print(f"\nProcessing refund for {amount:.2f} {currency}")
        return self.payment_processor.refund_payment(amount, currency)


if __name__ == "__main__":
    paypal = PaypalSDK()
    legacy_bank = LegacyBankSystem()

    paypal_adapter = PaypalAdapter(paypal)
    legacy_bank_adapter = LegacyBankSystemAdapter(legacy_bank)

    print("=== testing paypal ===")
    shop = ECommerceSystem(paypal_adapter)
    shop.checkout(100.00, "USD")
    shop.process_refund(50.00, "USD")
    shop.checkout(80.00, "EUR")

    print("=== testing legacy bank system ===")
    shop = ECommerceSystem(legacy_bank_adapter)
    shop.checkout(100.00, "USD")
    shop.process_refund(50.00, "USD")
    shop.checkout(80.00, "EUR")
