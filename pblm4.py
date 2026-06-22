"""6. 🔥 Challenging Problem (Important)

Create a class BankAccount:

attributes: account_holder, balance
create object with initial balance
print details like:
Account Holder: Aryan
Balance: 5000

👉 Next (don’t implement yet, just think):

How would you later add deposit and withdraw features?
⛔ Stop Here

Now YOU try:

Practice questions
Challenge problem

👉 When you're done, say: "check solutions"
Then I’ll:

Review / give solutions
Move to next topic: Methods in Classes """

class BankAccount:
    def __init__(self , account_holder , balance):
        self.account_holder = account_holder
        self.balance = balance
#creating object
account1 = BankAccount("Aryan" , 5000)
#accessing object attributes
print("Account Holder:", account1.account_holder)
print("Balance:", account1.balance)
#👉 Next (don’t implement yet, just think)
# How would you later add deposit and withdraw features?:
# To add deposit and withdraw features, we can define two methods within the BankAccount class: deposit() and withdraw().
# The deposit() method would take an amount as an argument and add it to the balance, while the withdraw() method would take an amount as an argument and subtract it from the balance, ensuring that the balance does not go negative.
# Here’s a simple implementation of these methods:

class BankAccount:
    def __init__(self , account_holder , balance):
        self.account_holder = account_holder
        self.balance = balance
        def deposite(self , amount):
            self.balance += amount
        def withdraw(self , amount):
            if amount <= self.balance:
                self.balance -= amount
            else:
                print("Insufficient balance")
