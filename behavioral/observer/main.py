from abc import ABC, abstractmethod
from typing import Any

# region observer section


class Observer(ABC):
    @abstractmethod
    def get_notif(self, data: Any):
        raise NotImplementedError


# endregion


# region subject section


class Subject(ABC):
    def __init__(self):
        self._observers: list["Observer"] = []

    def attach(self, observer: "Observer") -> None:
        if observer not in self._observers:
            self._observers.append(observer)

    def detach(self, observer: "Observer") -> None:
        if observer in self._observers:
            self._observers.remove(observer)

    def notify(self, data: Any) -> None:
        for observer in self._observers:
            observer.get_notif(data)


# endregion


# region order

class UserOrder(Subject):
    def __init__(self):
        Subject.__init__(self)
        self._is_final = False

    @property
    def is_final(self):
        return self._is_final

    @is_final.setter
    def is_final(self, value):
        if self._is_final != value:
            self._is_final = value
            self.notify(self)

# endregion


# region sms notification observer

class SmsNotificationObserver(Observer):
    def get_notif(self, data: Any):
        print(f"Handle sms notification in {self.__class__.__name__}")

# endregion


# region client code

if __name__ == "__main__":

    observer_1 = SmsNotificationObserver()

    user_order = UserOrder()

    user_order.attach(observer=observer_1)

    user_order.is_final = False
    user_order.is_final = True

# endregion
