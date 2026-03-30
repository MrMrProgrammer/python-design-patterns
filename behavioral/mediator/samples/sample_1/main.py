from abc import ABC, abstractmethod
from typing import List


class ChatRoomMediator(ABC):
    @abstractmethod
    def send_message(self, message: str, user: "User"):
        raise NotImplementedError

    @abstractmethod
    def add_user(self, user: "User"):
        raise NotImplementedError


class ChatRoom(ChatRoomMediator):
    def __init__(self) -> None:
        self._users: List["User"] = []

    def send_message(self, message: str, user: "User"):
        for db_user in self._users:
            if user is not db_user:
                db_user.receive_message(message=message)

    def add_user(self, user: "User"):
        if user not in self._users:
            self._users.append(user)


class User:
    def __init__(self, name: str, mediator: ChatRoomMediator) -> None:
        self.name = name
        self.mediator = mediator
        self.mediator.add_user(user=self)

    def __str__(self) -> str:
        return self.name

    def __repr__(self) -> str:
        return str(self)

    def send_message(self, message: str):
        self.mediator.send_message(message=message, user=self)

    def receive_message(self, message: str):
        print(f"User {self} received message: {message}")


if __name__ == "__main__":
    chatroom = ChatRoom()

    user_1 = User(name="user1", mediator=chatroom)
    user_2 = User(name="user2", mediator=chatroom)
    user_3 = User(name="user3", mediator=chatroom)

    user_1.send_message("Hello, world!")
    print("---------------------------")
    user_2.send_message("Hello, world!")
