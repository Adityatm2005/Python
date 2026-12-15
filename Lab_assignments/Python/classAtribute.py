# 10.Write a Python program using a private attribute and getter/deposit methods to protect a bank account balance.

class BankAccount:
    def __init__(self, holder, balance = 0):
        self.holder = holder
        self.__balance = balance
    def get_balance(self):
        return self.__balance
    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited ₹{amount}. New balance: ₹{self.__balance}")
        else:
            print("Invalid deposit amount. Please enter a positive value.")

account = BankAccount("Rohan", 1000)
print("Account Holder:", account.holder)
print("Initial Balance:", account.get_balance())
account.deposit(500)    # Valid deposit
account.deposit(-200)