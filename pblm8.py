class car:
    wheels = 4 

    def __init__(self , brand):
        self.brand = brand
#creating object
car1 = car("toyota")
print(car1.brand)
print(car1.wheels)