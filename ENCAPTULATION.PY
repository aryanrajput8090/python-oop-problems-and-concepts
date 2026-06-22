#encaptulation : wrapping data and methods that work on that data within a single unit and restricting access to some of the object's components. This is a fundamental concept in object-oriented programming (OOP) that helps to protect the integrity of the data and prevent unintended interference.
#In Python, we can achieve encapsulation by using private variables and methods. Private variables and methods are those that cannot be accessed directly from outside the class. In Python, we can indicate that a variable or method is private by prefixing its name with an underscore (_).
#Encapsulation = Data ko hide karna + controlled access dena

#Example of encapsulation in Python:
class BankAccount:
    def __init__(self , balance):
        self.__balance = balance # Private variable
    def deposit(self , amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Invalid deposit amount.")
    def withdraw(self , amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"withdrawn {amount}. New balance: {self.__balance}")
        else:
            print("Invalid withdraw amount or insufficient funds.")
#creating an object of BankAccount
account = BankAccount(1000)
account.deposit(500)  # Deposited 500. New balance: 1500
account.withdraw(200)   # withdrawn 200. New balance: 1300
account.withdraw(2000)  # Invalid withdraw amount or insufficient funds.
#Trying to access private variable directly (will raise an error)
# print(account.__balance)  # AttributeError: 'BankAccount' object has no attribute '__balance'
#To access the private variable, we can use a public method (getter) that returns the value of the private variable:
class BankAccount:
    def __init__(self , balance):
        self.__balance = balance # Private variable
    def deposit(self , amount):
        if amount > 0:
            self.__balance += amount
            print(f"Deposited {amount}. New balance: {self.__balance}")
        else:
            print("Invalid deposit amount.")
    def withdraw(self , amount):
        if amount > 0 and amount <= self.__balance:
            self.__balance -= amount
            print(f"withdrawn {amount}. New balance: {self.__balance}")
        else:
            print("Invalid withdraw amount or insufficient funds.")
    def get_balance(self):
        return self.__balance # public method to access private variable
#creating an object of BankAccount
account = BankAccount(1000)
account.deposit(500)  # Deposited 500. New balance: 1500
account.withdraw(200)   # withdrawn 200. New balance: 1300
account.withdraw(2000)  # Invalid withdraw amount or insufficient funds.
print("Current balance:"  , account.get_balance())

#Encapsulation helps to protect the integrity of the data and prevent unintended interference. By using private variables and methods, we can ensure that the internal state of an object is not modified directly from outside the class, which can help to prevent bugs and maintain the consistency of the data. 
#Encapsulation also allows us to change the internal implementation of a class without affecting the code that uses the class, as long as the public interface remains the same. This can make our code more flexible and easier to maintain.
#In summary, encapsulation is a fundamental concept in object-oriented programming that helps to protect the integrity of the data and prevent unintended interference by wrapping data and methods that work on that data within a single unit and restricting access to some of the object's components.

#getters and setters are methods that allow us to access and modify the private variables of a class. A getter method is used to retrieve the value of a private variable, while a setter method is used to set the value of a private variable.
#Example of getters and setters in Python: