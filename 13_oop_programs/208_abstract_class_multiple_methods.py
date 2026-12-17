
# Program 208: Abstract Class with Multiple Abstract Methods

# Import ABC and abstractmethod
from abc import ABC, abstractmethod


# Create an abstract class
class Shape(ABC):

    # First abstract method
    @abstractmethod
    def calculate_area(self):
        pass

    # Second abstract method
    @abstractmethod
    def calculate_perimeter(self):
        pass


# Create a child class
class Rectangle(Shape):

    # Constructor
    def __init__(self, length, width):
        self.length = length
        self.width = width

    # Implement the first abstract method
    def calculate_area(self):

        # Area = length * width
        area = self.length * self.width

        return area

    # Implement the second abstract method
    def calculate_perimeter(self):

        # Perimeter = 2 * (length + width)
        perimeter = 2 * (self.length + self.width)

        return perimeter


# Create an object of Rectangle
rectangle = Rectangle(10, 5)

# Calculate and display area
print("Area:", rectangle.calculate_area())

# Calculate and display perimeter
print("Perimeter:", rectangle.calculate_perimeter())


# Expected Output:
# Area: 50
# Perimeter: 30
