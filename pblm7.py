#Easy
class Car:
    def start(self):
        print("Car started")
    def stop(self):
        print("car stopped")

#creating object
car1 = Car()
car1.start()
car1.stop()

"""Medium:

Create a class Calculator

method: add(a, b) → returns sum"""

class Calculator:
    def add(self, a, b):
        return a+b
#creating object    
calc = Calculator()
result = calc.add(5, 3)
print("Result:", result)

"""Challenging Problem

Create a class ATM:

attributes: balance
methods:
deposit(amount)
withdraw(amount)
check_balance()

⚠️ Logic:

If withdraw > balance → print "Insufficient Balance"""

class ATM:
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient Balance")
    def check_balance(self):
        print("Balance:", self.balance)
#creating object
atm = ATM(1000)
atm.check_balance()
atm.deposit(500)
atm.check_balance()
atm.withdraw(200)
atm.check_balance()
atm.withdraw(1500)
atm.check_balance()