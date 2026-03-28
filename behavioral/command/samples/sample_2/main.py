from behavioral.command.samples.sample_2.bank import Bank
from behavioral.command.samples.sample_2.commands import (Batch, Deposit,
                                                          Transfer, Withdrawal)
from behavioral.command.samples.sample_2.controller import BankController


def main():
    bank = Bank()

    controller = BankController()

    account_1 = bank.create_account(name="Mohammad")
    account_2 = bank.create_account(name="Reza")
    account_3 = bank.create_account(name="Iman")

    controller.execute(Deposit(account=account_1, amount=100))
    controller.execute(Withdrawal(account=account_1, amount=20))
    controller.undo()
    controller.execute(
        Transfer(from_account=account_1, to_account=account_2, amount=50)
    )
    print(account_1)
    print(account_2)

    controller.execute(
        Batch(
            commands=[
                Deposit(account=account_1, amount=100_000),
                Deposit(account=account_2, amount=100_000),
                Deposit(account=account_3, amount=50_000),
                Transfer(
                    from_account=account_2,
                    to_account=account_1,
                    amount=10_000
                ),
                Transfer(
                    from_account=account_1,
                    to_account=account_3,
                    amount=300_000
                )
            ]
        )
    )

    print(bank)


if __name__ == "__main__":
    main()
