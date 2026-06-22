class Vehicle:
    def __init__(self , brand):
        self.brand = brand

class car(Vehicle):
    def __init__(self , brand , price):
        self.price = price
        super().__init__(brand)

class ElectricCar(car):
    def __init__(self , brand , price , bettery):
        self.bettery = bettery
        super().__init__(brand ,price)

#creating object:

e1 = ElectricCar("LEmbo" , 400000000 , "1500000mah")
print(e1.price , e1.brand , e1.bettery )