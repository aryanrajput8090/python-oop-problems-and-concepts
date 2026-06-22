from abc import ABC , abstractmethod

class Payment(ABC):
    @abstractmethod
    def pay(self , amount):
        pass

class CreditCardPayment(Payment):
    def pay(self , amount):
        print(f"paying {amount} using credit card")


ccp = CreditCardPayment()
ccp.pay(100)

