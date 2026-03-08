from .abstractions import SmsSenderBase, SmsSenderFactoryBase
from .senders import KavenegarSmsSender, ParsgreenSmsSender


class KavenegarSmsSenderFactory(SmsSenderFactoryBase):
    def create_sms_sender(self) -> SmsSenderBase:
        return KavenegarSmsSender()


class ParsgreenSmsSenderFactory(SmsSenderFactoryBase):
    def create_sms_sender(self) -> SmsSenderBase:
        return ParsgreenSmsSender()


def get_sender_factory(sender_name: str) -> SmsSenderFactoryBase:
    senders = {
        "kavenegar": KavenegarSmsSenderFactory,
        "parsgreen": ParsgreenSmsSenderFactory
    }

    if sender_name in senders:
        return senders[sender_name]()

    raise ValueError(f"{sender_name} does not exist")
