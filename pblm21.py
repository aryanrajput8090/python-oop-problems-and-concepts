class Bank:
    def __init__(self):
        self.__balance = 0 #private variable

    def deposit(self , amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount} , new balance : {self.__balance}")
    def withdraw(self , amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"Withdrawn {amount} , new balance : {self.__balance}")
        else:
            print("Insufficient balance or invalid amouhnt")

    def get_balance(self):
        return self.__balance
    
b1 = Bank()
b1.deposit(1000)
