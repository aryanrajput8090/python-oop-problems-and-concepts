class Employee:
    company = "Google"

    def __init__(self , name , salary):
        self.name = name
        self.salary = salary
#creating object
emp1 = Employee("Aryan" , 50000)
emp2 = Employee("Rohan" , 60000)
#accessing class variable
print(emp1.company)
print(emp2.company)
#accessing instance variable
print(emp1.name , emp1.salary)
print(emp2.name , emp2.salary)
#modifying class variable
Employee.company = "Microsoft"
print(emp1.company)
print(emp2.company)