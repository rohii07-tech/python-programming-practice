
# Program 186: Create a Constructor Using __init__()

# Define a class named Student
class Student:

    # Constructor
    # It runs automatically when an object is created
    def __init__(self, name, age):

        # Initialize instance attributes
        self.name = name
        self.age = age

    # Method to display student details
    def display(self):

        # Access object attributes using self
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("--------------------")


# Create the first object
# __init__() automatically receives "Rohini" and 23
student1 = Student("Rohini", 23)

# Create the second object
student2 = Student("Rahul", 24)

# Create the third object
student3 = Student("Priya", 22)


# Display student details
student1.display()
student2.display()
student3.display()


# Expected Output:
# Student Name: Rohini
# Age: 23
# --------------------
# Student Name: Rahul
# Age: 24
# --------------------
# Student Name: Priya
# Age: 22
# --------------------
