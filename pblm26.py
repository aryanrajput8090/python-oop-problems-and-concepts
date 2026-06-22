from abc import ABC ,  abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

class Bike(Vehicle):
    def start(self):
        print("Starting the bike")

b = Bike()
b.start()