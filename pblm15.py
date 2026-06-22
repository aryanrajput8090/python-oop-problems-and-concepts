class person:
    def __init__(self , name , age):
        self.name = name
        self.age = age
    def display(self):
        print(f"Name: {self.name} Age: {self.age}")

class student(person):
    def __init__(self , name , age , roll_no):
        super().__init__(name , age) # calling parent class constructor
        self.roll_no = roll_no

p1 = person("Aryan" , 19)
p1.display()
print("name:" , p1.name) # Accessing instance variable directly
print("age:" , p1.age)   # Accessing instance variable directly


s1 = student("Aryan" , 19 , 101)
s1.display()
print("roll no:" , s1.roll_no) # Accessing instance variable directly

# the student class inherits the properties and behaviors of the person class, so we can create an object of the student class and call the display method, which is defined in the person class. We can also access the instance variables of the student class directly, such as roll_no. The super() function is used to call the constructor of the parent class (person) to initialize the name and age attributes for the student class. This allows us to reuse the code in the person class and avoid duplication. Inheritance promotes code reusability and establishes a natural hierarchical relationship between classes, making it easier to manage and maintain our code.
