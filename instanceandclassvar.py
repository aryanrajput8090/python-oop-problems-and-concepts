#instance and class variable
class student:
    school_name = "ABC school" #class variable
    def __init__(self , name , age):
        self.name = name #instance variable
        self.age = age #instance variable
#creating object
student1 = student("Aryan" , 20)
student2 = student("Rohan" , 22)
#accessing class variable
print(student1.school_name)
print(student2.school_name)
#accessing instance variable
print(student1.name , student1.age)
print(student2.name , student2.age)

#Modify class variable
student.school_name = "aryan school"
print(student1.school_name)

student1.school_name = "rohan school"
print(student1.school_name)
print(student2.school_name)