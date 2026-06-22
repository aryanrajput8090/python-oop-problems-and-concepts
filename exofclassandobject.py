#Easy example of class and object in python
#Example 2 : Easy
class car:
    def __init__(self , brand , model):
        self.brand = brand
        self.model = model
#creating object
car1 = car("Toyota" , "Camry")
car2 = car("Honda" , "Civic")
#accessing object attributes
print(car1.brand, car2.model)

#Example 3 : slightly better