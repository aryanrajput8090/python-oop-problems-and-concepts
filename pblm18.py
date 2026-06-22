#inheritence challenging pblm:
"""Class BankAccount
attributes: balance
method: deposit(amount)
method: withdraw(amount)
Class SavingsAccount inherits BankAccount
adds method: add_interest() (adds 5% to balance)

👉 Task: Implement the BankAccount and SavingsAccount classes with the specified attributes and methods."""
class BankAccount:
    def __init__(self ,balance):
        self.balance = balance
    def deposit(self , amount):
        if amount >0:
            self.balance += amount
            print(f"deposited {amount} , new balance: {self.balance}")
    def withdraw(self , amount):
        if amount >0 and amount <= self.balance:
            self.balance -= amount
            print(f"withdrawn {amount} , new balance: {self.balance}")
        else :
            print("insufficient balance or invalid amount")
class SavingsAccount(BankAccount):
    def add_interest(self):
        interest = self.balance * 0.05
        self.balance += interest
        print(f"interest added: {interest} , new balance: {self.balance}")
#creating an object of SavingsAccount
s1 = SavingsAccount(1000)
s1.deposit(500)
s1.withdraw(200)
s1.add_interest()
