class Employee:
    def __init__(self , name , salary):
        self.name = name 
        self.salary = salary
    
class Manager(Employee):
    def __init__(self ,name , salary ,team):
        self.team = team

        super().__init__(name , salary)

m1 =Manager ("Aryann" , 500000, 10)
print(m1.salary ,m1.team)