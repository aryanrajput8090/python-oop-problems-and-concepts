class BankAccount:
    def __init__(self , account_holder , balance):
        self.account_holder = account_holder
        self.balance = balance
    def deposit(self , amount):
        self.balance += amount
    def withdraw(self , amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient funds")
#creating object
account1 = BankAccount("Aryan" , 5000)
#accessing object attributes
print("Account Holder:" , account1.account_holder)
account1.deposit(2000)
account1.balance
#withdrawing money
account1.withdraw(3000)
account1.balance
print("balance after withdrawal:" , account1.balance)
#withdrawing money more than balance
#account1.withdraw(5000)

#account1.balance
