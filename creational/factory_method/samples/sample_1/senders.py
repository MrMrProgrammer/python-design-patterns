from typing import Any, List

from .abstractions import SmsSenderBase


class KavenegarSmsSender(SmsSenderBase):
    def send_single_message(self, receiver: str, message: str) -> Any:
        print(f"Sms has been sent to {receiver} via Kavenegar")

    def send_group_message(self, receivers: List[str], message: str) -> Any:
        print(f"Sms has been sent to {receivers} via Kavenegar")


class ParsgreenSmsSender(SmsSenderBase):
    def send_single_message(self, receiver: str, message: str) -> Any:
        print(f"Sms has been sent to {receiver} via Parsgreen")

    def send_group_message(self, receivers: List[str], message: str) -> Any:
        print(f"Sms has been sent to {receivers} via Parsgreen")
