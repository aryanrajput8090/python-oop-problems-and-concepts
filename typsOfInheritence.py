#types of inheritence:
#1. Single Inheritance: In single inheritance, a subclass inherits from a single superclass. This is the most basic form of inheritance where a child class derives properties and behaviors from one parent class.
#Example:
class parent:
    def display(self):
        print("this is parent class")
class child(parent):
    def display(self):
        print("this is child class")
c = child()
c.display()
#2. Multiple Inheritance: In multiple inheritance, a subclass can inherit from more than one superclass. This allows the child class to combine the properties and behaviors of multiple parent classes.
#Example:
class father:
    def skill1(self):
        print("father's skill: programming")
class mother:
    def skill2(self):
        print("mother's skill: cooking")
class child(father , mother):
    def skill3(self):
        print("child's skill: gaming")
c = child()
c.skill1() # Inherited from father class
c.skill2() # Inherited from mother class
c.skill3() # Child's own method

#3. Multilevel Inheritance: In multilevel inheritance, a subclass inherits from another subclass, creating a chain of inheritance. This allows for a more complex hierarchy of classes where each subclass can add its own properties and behaviors while still inheriting from the previous classes in the chain.
#Example:
class grandparent:
    def skill1(self):
        print("grandparent's skill: gardening")
class parent(grandparent):
    def skill2(self):
        print("parent's skill: programming")
class child(parent):
    def skill3(self):
        print("child's skill: gaming")
c = child()
c.skill1() #inherited from grandparent class
c.skill2() #inherited from parent class
c.skill3() #child's own method
#child class inherits from parent class, which in turn inherits from grandparent class, allowing the child class to access the skills of both the parent and grandparent classes. This demonstrates how multilevel inheritance allows for a hierarchical structure of classes where each level can build upon the previous one.

#4. Hierarchical Inheritance: In hierarchical inheritance, multiple subclasses inherit from a single superclass. This allows for a common base class to be shared among multiple child classes, each of which can have its own unique properties and behaviors while still inheriting the common features from the parent class.
#Example:
class parent:
    def skill1(self):
        print("parent's skill: programming")
class child1(parent):
    def skill2(self):
        print("child1's skill: gaming")
class child2(parent):
    def skill3(self):
        print("child2's skill: cooking")
c1 = child1()
c2 = child2()
c1.skill1() # Inherited from parent class
c2.skill1() # Inherited from parent class
c1.skill2() # child1's own method
c2.skill3() # child2's own method

#5. Hybrid Inheritance: Hybrid inheritance is a combination of two or more types of inheritance. It allows for a more complex and flexible class hierarchy where subclasses can inherit from multiple parent classes, and those parent classes can also have their own subclasses. This type of inheritance can be useful in situations where you want to combine the features of different classes while still maintaining a clear and organized structure.
#Example:
class A:
    def skill1(self):
        print("Class A skill: programming")
class B(A):
    def skill2(self):
        print("Class B skill: cooking")
class C(A):
    def skill3(self):
        print("Class C skill: gaming")
class D(B , C):
    def skill4(self):
        print("Class D skill: painting")
d = D()
d.skill1() #inherite from class A
d.skill2() #inherite from class B
d.skill3() #inherite from class C
d.skill4() #class D's own method
#In this example, class D inherits from both class B and class C, which in turn inherit from class A. This allows class D to access the skills of all three classes (A, B, and C) while also having its own unique skill (painting). This demonstrates how hybrid inheritance can combine multiple types of inheritance to create a more complex and flexible class hierarchy.
#its like

# a child class D inherits from both parent classes B and C, which in turn inherit from a common parent class A. This allows class D to access the skills of all three classes (A, B, and C) while also having its own unique skill (painting). This demonstrates how hybrid inheritance can combine multiple types of inheritance to create a more complex and flexible class hierarchy.

#In summary, inheritance is a powerful feature in object-oriented programming that allows for code reusability and the creation of hierarchical relationships between classes. The different types of inheritance (single, multiple, multilevel, hierarchical, and hybrid) provide various ways to structure and organize classes based on their relationships and functionalities. Understanding these types of inheritance can help developers design more efficient and maintainable code.

