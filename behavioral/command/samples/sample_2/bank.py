import random
import string
from dataclasses import dataclass, field

from .account import Account


@dataclass
class Bank:
    accounts: dict[str, Account] = field(default_factory=dict)

    def create_account(self, name: str) -> Account:
        number = "".join(random.choices(population=string.digits, k=16))
        account = Account(name=name, number=number)
        self.accounts[number] = account
        return account

    def get_account(self, number: str) -> Account:
        return self.accounts[number]

    def __repr__(self) -> str:
        return f"<Bank accounts={self.accounts} />"

    def __str__(self) -> str:
        return repr(self)
