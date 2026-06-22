#Types of Methods

#(Instance, Class, Static) 

#instance method

class Student:
    def __init__(self , name , age ):
        self.name = name 
        self.age = age
    def info(self):
        print("name :" , self.name)
        print("age :" , self.age)
#creating object

s1 = Student("Aryan" , 20 )
s2 = Student("Rohan" , 21 )
s1.info()
s2.info()

#class method

class Student:
    school = "ABC school"
    @classmethod # @ is called decorator
    def change_school(cls , new_school):
        cls.school = new_school
#creating object
s1 = Student()
s2 = Student()
print("Before changing school:")
print(s1.school)
print(s2.school)
#changing school using class method
Student.change_school("XYZ school")
print("After changing school:")
print(s1.school)
print(s2.school)


#static method

class Math:
    @staticmethod
    def add(a , b):
        return a+ b

result = Math.add(5, 3)
print("The sum is:" , result)
