
# Program 188: Constructor with Default Parameters

# Define a class named Student
class Student:

    # Constructor with default parameters
    def __init__(self, name, age=23, course="Python"):

        # Initialize instance attributes
        self.name = name
        self.age = age
        self.course = course

    # Method to display student details
    def display(self):

        # Display object information
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("--------------------")


# Create the first object
# Only name is provided
# Default age = 23 and course = Python
student1 = Student("Rohini")

# Create the second object
# Name and age are provided
# Default course = Python
student2 = Student("Rahul", 24)

# Create the third object
# All values are provided
student3 = Student("Priya", 22, "Data Science")


# Display student details
student1.display()
student2.display()
student3.display()


# Expected Output:
# Student Name: Rohini
# Age: 23
# Course: Python
# --------------------
# Student Name: Rahul
# Age: 24
# Course: Python
# --------------------
# Student Name: Priya
# Age: 22
# Course: Data Science
# --------------------
