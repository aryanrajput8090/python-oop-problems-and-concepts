#Methods in classes


class dog:
    def bark(self):
        print("woof")

d1 = dog()
d1.bark()

#example 2 : Easy
class student :
    def __init__(self , name  , age):
        self.name = name
        self.age = age
    def greet(self):
        print("Hello , my name is " + self.name + " and I am " + str(self.age) + " years old")
s1 = student("Aryan" , 20)
s1.greet()

#example 3 : slightly better and useful

class BankAccount:
    def __init__(self , account_holder , balance):
        self.accont_holder = account_holder
        self.balance = balance
    def deposit(self , amount):
        self.balance += amount
    def withdraw(self , amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient funds")

        def show_balance(self):
            print("Balance:" , self.balance)
#creating object
account1 = BankAccount("Aryan" , 5000)
#accessing object attributes
print("Account Holder:" , account1.accont_holder)
account1.show_balance()
#depositing money
account1.deposit(2000)
account1.show_balance()
#withdrawing money
account1.withdraw(3000)
account1.show_balance()
#withdrawing money more than balance
account1.withdraw(5000)
account1.show_balance()
