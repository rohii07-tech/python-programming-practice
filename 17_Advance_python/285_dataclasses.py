
# Program 285: Dataclasses in Python

# Import the dataclass decorator.
from dataclasses import dataclass


# Example 1: Create a simple dataclass.

@dataclass
class Employee:

    # Define employee attributes with type hints.
    name: str
    age: int
    department: str


# Create an Employee object.
employee1 = Employee("Rohini", 25, "IT")

# Display employee information.
print("Employee Details:", employee1)


# Example 2: Access dataclass attributes.

print("Employee Name:", employee1.name)
print("Employee Age:", employee1.age)
print("Department:", employee1.department)


# Example 3: Create multiple objects.

employee2 = Employee("Amit", 28, "HR")
employee3 = Employee("Priya", 26, "Finance")

print("Employee 2:", employee2)
print("Employee 3:", employee3)


# Example 4: Compare dataclass objects.

employee4 = Employee("Rohini", 25, "IT")

# Dataclasses automatically support equality comparison.
print("Are employee1 and employee4 equal?", employee1 == employee4)


# Example 5: Use default values.

@dataclass
class Student:

    name: str
    age: int
    course: str = "Python"

# Course has a default value of Python.
student1 = Student("Rohini", 22)

print("Student Details:", student1)


# Example 6: Update object attributes.

employee1.department = "Software Development"

print("Updated Employee:", employee1)


# Expected Output:

# Employee Details: Employee(name='Rohini', age=25, department='IT')
# Employee Name: Rohini
# Employee Age: 25
# Department: IT
# Employee 2: Employee(name='Amit', age=28, department='HR')
# Employee 3: Employee(name='Priya', age=26, department='Finance')
# Are employee1 and employee4 equal? True
# Student Details: Student(name='Rohini', age=22, course='Python')
# Updated Employee: Employee(name='Rohini', age=25, department='Software Development')
