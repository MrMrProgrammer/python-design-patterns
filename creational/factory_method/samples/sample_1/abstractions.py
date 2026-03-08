from abc import ABC, abstractmethod
from typing import Any, List


class SmsSenderBase(ABC):
    @abstractmethod
    def send_single_message(self, receiver: str, message: str) -> Any:
        """
        this method sends single message to receiver
        :param receiver: phone number of the receiver
        :param message: message text
        :return: anything
        """
        raise NotImplementedError

    @abstractmethod
    def send_group_message(self, receivers: List[str], message: str) -> Any:
        """
        this method sends group message to receivers
        :param receivers: list of receivers
        :param message: message text
        :return: anything
        """
        raise NotImplementedError


class SmsSenderFactoryBase(ABC):
    @abstractmethod
    def create_sms_sender(self) -> SmsSenderBase:
        raise NotImplementedError
