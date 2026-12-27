class BalanceException(Exception):
    pass


class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise BalanceException("Deposit amount must be greater than zero.")

        self.balance += amount
        print(f"{amount} deposited successfully.")

    def withdraw(self, amount):
        if amount <= 0:
            raise BalanceException("Withdrawal amount must be greater than zero.")

        if amount > self.balance:
            raise BalanceException("Insufficient balance.")

        self.balance -= amount
        print(f"{amount} withdrawn successfully.")

    def show_balance(self):
        print(f"{self.owner}'s balance is: {self.balance}")


taha = BankAccount("Taha", 5000)

try:
    taha.deposit(-100)
except BalanceException as error:
    print(f"Error: {error}")

taha.show_balance()