from abc import ABC, abstractmethod
from typing import Optional


class AuthHandler(ABC):
    def __init__(self) -> None:
        self._next_handler: Optional["AuthHandler"] = None

    def set_next(self, handler: "AuthHandler") -> "AuthHandler":
        self._next_handler = handler
        return handler

    @abstractmethod
    def handle(self, request: dict) -> str:
        pass

    def pass_to_next(self, request: dict) -> str:
        if self._next_handler:
            return self._next_handler.handle(request)

        return "Authentication failed: Insufficient credentials"


class IPWhiteListHandler(AuthHandler):
    def handle(self, request: dict) -> str:
        if request.get("ip") in ["192.168.1.1", "10.0.0.1"]:
            print(f"{self.__class__.__name__}: IP verified")
            return self.pass_to_next(request)

        return f"{self.__class__.__name__}: Untrusted IP address"


class PasswordHandler(AuthHandler):
    def handle(self, request: dict) -> str:
        if (
            request.get("username") == "admin"
            and
            request.get("password") == "secure123"
        ):
            print(f"{self.__class__.__name__}: Credential verified")
            return self.pass_to_next(request)

        return f"{self.__class__.__name__}: Invalid Credentials"


class TwoFactorHandler(AuthHandler):
    def handle(self, request: dict) -> str:
        if request.get("2fa_code") == "123456":
            print(f"{self.__class__.__name__}: 2FA verified")
            return self.pass_to_next(request)

        return f"{self.__class__.__name__}: Invalid 2FA code"


class SessionHandler(AuthHandler):
    def handle(self, request: dict) -> str:
        if request.get("session_token") == "qwe123":
            print(f"{self.__class__.__name__}: Session verified")
            return "Authentication successful. Access granted"

        return f"{self.__class__.__name__}: Invalid session"


def client_code(handler: AuthHandler, requests: list[dict]) -> None:
    for request in requests:
        print(f"\nAttempting to authenticate {request.get("username")}...")
        result = handler.handle(request)
        print(result)


if __name__ == "__main__":
    ip_handler = IPWhiteListHandler()
    password_handler = PasswordHandler()
    two_factor_handler = TwoFactorHandler()
    session_handler = SessionHandler()

    ip_handler.set_next(
        password_handler
    ).set_next(
        two_factor_handler
    ).set_next(
        session_handler
    )

    requests = [
        {
            "ip": "192.168.1.1",
            "username": "admin",
            "password": "secure123",
            "2fa_code": "123456",
            "session_token": "qwe123"
        }
    ]

    client_code(ip_handler, requests)
