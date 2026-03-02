from abc import ABC

class Vehicle(ABC):
    def task():
        pass

class BMW(Vehicle):
    def task():
        print("My max mileage is 20, and my max speed is 240")


class Ferrari(Vehicle):
    def task():
        print("My max mileage is 30, and my max speed 300")

B = BMW()
B.task()

F = Ferrari()
F.task()