#instance method
class Dog:
    def __init__(self , name , age):
        self.name = name
        self.age = age
    def info(self):
        print("Name :" , self.name)
        print("Age :" , self.age)
#creating object
d1 = Dog("Buddy" , 3)
d2 = Dog("Max" , 5)
d1.info()
d2.info()
