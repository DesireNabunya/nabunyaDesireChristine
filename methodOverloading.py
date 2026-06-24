# Lab 1 Exercise 1: Create a method overloading and overriding that completes a banking system
# The parent class is Transaction and the child classes are Deposit, Withdrawal, and Transfer.
# Demonstrate a customer depositing, withdrawing, and transferring funds.

class Transaction:
    def __init__(self, name, account_id, balance=0):
        self.name = name
        self.account_id = account_id
        self.balance = balance

    def display_info(self):
        print(f"Customer: {self.name}")
        print(f"Account ID: {self.account_id}")
        print(f"Balance: ${self.balance:.2f}")

    def process(self, amount=0, target_account=None):
        """Simulated method overloading:
        - No arguments: show account information
        - amount only: show a generic transaction summary
        - amount and target_account: show transfer details
        """
        if amount == 0 and target_account is None:
            print("No transaction specified.")
            self.display_info()
        elif target_account is None:
            print(f"Processing a generic transaction of ${amount:.2f} for {self.name}.")
        else:
            print(f"Transferring ${amount:.2f} from {self.name} to {target_account.name}.")


class Deposit(Transaction):
    def __init__(self, name, account_id, balance=0):
        super().__init__(name, account_id, balance)

    def process(self, amount=0, target_account=None):
        if amount <= 0:
            print("Deposit amount must be greater than zero.")
            return
        self.balance += amount
        print(f"Deposited ${amount:.2f} into {self.name}'s account.")
        self.display_info()

    def display_info(self):
        print("--- Deposit Transaction ---")
        super().display_info()


class Withdrawal(Transaction):
    def __init__(self, name, account_id, balance=0):
        super().__init__(name, account_id, balance)

    def process(self, amount=0, target_account=None):
        if amount <= 0:
            print("Withdrawal amount must be greater than zero.")
            return
        if amount > self.balance:
            print("Insufficient funds for withdrawal.")
            return
        self.balance -= amount
        print(f"Withdrew ${amount:.2f} from {self.name}'s account.")
        self.display_info()

    def display_info(self):
        print("--- Withdrawal Transaction ---")
        super().display_info()


class Transfer(Transaction):
    def __init__(self, name, account_id, balance=0):
        super().__init__(name, account_id, balance)

    def process(self, amount=0, target_account=None):
        if target_account is None:
            print("A target account must be provided for transfer.")
            return
        if amount <= 0:
            print("Transfer amount must be greater than zero.")
            return
        if amount > self.balance:
            print("Insufficient funds for transfer.")
            return
        self.balance -= amount
        target_account.balance += amount
        print(f"Transferred ${amount:.2f} from {self.name} to {target_account.name}.")
        self.display_info()
        print("--- Target Account After Transfer ---")
        target_account.display_info()

    def display_info(self):
        print("--- Transfer Transaction ---")
        super().display_info()


if __name__ == "__main__":
    account_a = Deposit("Amina", "A100", balance=1500.00)
    account_b = Withdrawal("Brian", "B200", balance=500.00)
    account_c = Transfer("Chris", "C300", balance=800.00)

    print("\n1) Deposit example")
    account_a.process(250.00)

    print("\n2) Withdrawal example")
    account_b.process(100.00)

    print("\n3) Transfer example")
    account_c.process(200.00, target_account=account_a)

    print("\n4) Demonstrate overloaded process() with no arguments")
    account_a.process()
