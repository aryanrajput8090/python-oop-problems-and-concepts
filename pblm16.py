#easy exp:
class vehicle:
    def __init__(self , name , model):
        self.name = name
        self.model = model
    def display(self):
        print(f"Name: {self.name} , Model : {self.model}")

class car(vehicle):
    def __init__(self ,name , model , price):
        super().__init__(name , model)
        self.price = price

c1 = car("BMW" , "X5" , 50000)
c1.display()
print("price: " , c1.price) 
#In this example, we have a parent class called vehicle that has two instance variables, name and model, and a method called display that prints the name and model of the vehicle. The car class is a child class that inherits from the vehicle class and adds an additional instance variable called price. The car class also has its own constructor that calls the constructor of the parent class using super() to initialize the name and model attributes. We can create an object of the car class and call the display method to see the name and model of the car, as well as access the price attribute directly. This demonstrates how inheritance allows us to reuse code from the parent class and extend it with additional functionality in the child class.

#ex:
class vehicle:
    def start(self):
        print("vehicle is starting")
class car(vehicle):
    def start(self):
        print("car is starting")
v = vehicle()
v.start()
c = car()
c.start()