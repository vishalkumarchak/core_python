class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number  # Public variable
        self.__balance = balance  # Private variable (cannot be accessed directly)

    def deposit(self, amount):
        self.__balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount > self.__balance:
            print("Insufficient balance!")
        else:
            self.__balance -= amount
            print(f"Withdrawn: {amount}")

    def get_balance(self):
        return self.__balance  # Accessing private variable via method

# Creating an object
acc = BankAccount("123456", 5000)
acc.deposit(2000)
acc.withdraw(1000)
print("Balance:", acc.get_balance())

# Trying to access private variable directly (will raise an error)
# print(acc.__balance)  # AttributeError
