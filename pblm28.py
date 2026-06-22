#CHALENGING PROBLEM :

from abc import ABC , abstractmethod

class BankAccount(ABC):
    @abstractmethod

    def deposit(self , amount):
        pass
    def withdraw(self, amount):
        pass

class SavingsAccount(BankAccount):
    def __init__(self , balance = 0):
        self.balance = balance
    def deposit(self , amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount} , new balance : {self.balance}")
    def withdraw(self, amount):
        if amount > 0 and amount <= self.balance:
            self.balance -= amount
            print(f"Withdrawn {amount} , new balance : {self.balance}")
        else:
            print("Insufficient balance or invalid amount")
# abstraction 