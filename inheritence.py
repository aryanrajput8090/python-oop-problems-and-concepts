#inheritence: inheritence is a fundamental concept in oop that allow a  new class to inherit the properties and behaviors of an existing class. The new class is called a subclass or child class, and the existing class is called a superclass or parent class. Inheritance promotes code reusability and establishes a natural hierarchical relationship between classes.
#In Python, we can create a subclass by defining a new class that inherits from an existing class. The subclass can override or extend the properties and behaviors of the superclass as needed.
#overriding: When a subclass provides a specific implementation of a method that is already defined in its superclass, it is called method overriding. This allows the subclass to modify or enhance the behavior of the inherited method while still maintaining the same method signature.
#overloading: Method overloading is a feature that allows a class to have multiple methods with the same name but different parameters. In Python, method overloading is not directly supported, but we can achieve similar functionality using default arguments or variable-length arguments.
#Example of inheritance in Python:
class Animal:
    def eat(self):
        print("Animal is eating.")
class Dog(Animal):
    def bark(self):
        print("Dog is barking.")
#creating an object of Dog class
dog = Dog()
dog.eat() # Inherited method from Animal class
dog.bark() # Dog's own method

#Example of method overriding in Python:

class Animal:
    def eat(self):
        print("Animal is eating.")
class Dog(Animal):
    def eat(self):
        print("Dog is eating.") # Overriding the eat method  
#creating an object of Dog class
d = Dog()
d.eat()

#Example of method overloading in Python

