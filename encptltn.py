# encaptulation:
#public variable:

class A:
    def __init__(self):
        self.name = "Aryan"  #can access from anywhhere


#Protected variable: _ 

class A:
    def __init__(self):
        self._name = "Aryan"  #by convention

#Private variable:

class A:
    def __init__(self):
        self.__name = "Aryan"  #cannot access directly outside class


#ex1:publlic
class student:
    def __init__(self ):
        self.name = "Aryan"

s1 = student()
print(s1.name)

#private variable

class Student:
    def __init__(self):
      self.__name = "Aryan"
    
    def get_name(self):
        return self.__name
    
s = Student()
print(s.get_name())





