from dataclasses import dataclass, field

from .account import Account
from .transaction import Transaction


@dataclass
class Deposit:
    account: Account
    amount: int

    @property
    def transaction_details(self):
        return f"${self.amount} to account {self.account.name}"

    def execute(self) -> None:
        self.account.deposit(amount=self.amount)
        print(f"Deposited {self.transaction_details}")

    def undo(self) -> None:
        self.account.withdraw(amount=self.amount)
        print(f"Undo deposit of {self.transaction_details}")

    def redo(self) -> None:
        self.account.deposit(amount=self.amount)
        print(f"Redo deposit of {self.transaction_details}")


@dataclass
class Withdrawal:
    account: Account
    amount: int

    @property
    def transaction_details(self):
        return f"${self.amount} to account {self.account.name}"

    def execute(self) -> None:
        self.account.withdraw(amount=self.amount)
        print(f"Withdrawn {self.transaction_details}")

    def undo(self) -> None:
        self.account.deposit(amount=self.amount)
        print(f"Undo withdraw of {self.transaction_details}")

    def redo(self) -> None:
        self.account.withdraw(amount=self.amount)
        print(f"Redo withdraw of {self.transaction_details}")


@dataclass
class Transfer:
    from_account: Account
    to_account: Account
    amount: int

    @property
    def transaction_details(self):
        return (
            f"${self.amount} from account {self.from_account.name}"
            f"to account {self.to_account.name}"
        )

    def execute(self) -> None:
        self.from_account.withdraw(amount=self.amount)
        self.to_account.deposit(amount=self.amount)
        print(self.transaction_details)

    def undo(self) -> None:
        self.from_account.deposit(amount=self.amount)
        self.to_account.withdraw(amount=self.amount)
        print(f"Undo transfer of {self.transaction_details}")

    def redo(self) -> None:
        self.from_account.withdraw(amount=self.amount)
        self.to_account.deposit(amount=self.amount)
        print(f"Redo transfer of {self.transaction_details}")


@dataclass
class Batch:
    commands: list[Transaction] = field(default_factory=list)

    def execute(self) -> None:
        completed_commands = []

        try:
            for command in self.commands:
                command.execute()
                completed_commands.append(command)

        except Exception as e:
            print(e)
            for command in reversed(completed_commands):
                command.undo()
                completed_commands.remove(command)

    def undo(self) -> None:
        for command in self.commands:
            command.undo()

    def redo(self) -> None:
        for command in self.commands:
            command.redo()
