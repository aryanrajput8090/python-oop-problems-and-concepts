# super + constructor inheritence: is used to call the constructor of the parent class from the child class. This allows us to initialize the attributes of the parent class in the child class without having to duplicate code. The super() function is used to call the constructor of the parent class, and it can also be used to call other methods of the parent class if needed. This promotes code reusability and helps maintain a clear and organized class hierarchy.
# Example:
class person:
    def __init__(self , name ):
        self.name = name
        print(f"Name : {self.name} ")

class student(person):
    def __init__(self, name ,age ):
        self.age = age
        print(f"Age : {self.age}")
        super().__init__(name)

s1 = student("Aryan" , 20)
print(s1)