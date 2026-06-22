#Medium
class Employee:
    def __init__(self , name , age , salary):
        self.name = name
        self.age = age
        self.salary = salary
        #creating #Create 2 objects and print:

#Name: ___ , Salary: ___
employee1 = Employee("John" , 30 , 50000)
employee2 = Employee("Jane" , 25 , 60000)
print(f"Name: {employee1.name} , salary: {employee1.salary}")
print(f"Name: {employee2.name} , salary: {employee2.salary}")
#