#inheritence mediam pblm:

class Employee:
    def __init__(self , name , salary):
        self.name = name
        self.salary = salary
    def display(self):
        print(f"name: {self.name} , salary: {self.salary}")

class Manager(Employee):
    def __init__(self , name , salary , team_size):
        super().__init__(name , salary) 
        self.team_size = team_size

m1 = Manager("Aryan" , 500000 , 10)
m1.display()
print("team_size :" , m1.team_size)

