
# Program 207: Abstraction in Python

# Import ABC and abstractmethod
from abc import ABC, abstractmethod


# Create an abstract class
class Vehicle(ABC):

    # Define an abstract method
    @abstractmethod
    def start(self):
        pass


# Create a child class
class Car(Vehicle):

    # Implement the abstract method
    def start(self):
        print("Car starts using an engine")


# Create an object of Car
car = Car()

# Call the implemented method
car.start()


# Expected Output:
# Car starts using an engine
