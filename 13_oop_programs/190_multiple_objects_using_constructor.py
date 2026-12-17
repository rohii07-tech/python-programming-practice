
# Program 190: Create Multiple Objects Using a Constructor

# Define a class named Student
class Student:

    # Constructor with three parameters
    def __init__(self, name, age, course):

        # Initialize instance attributes
        self.name = name
        self.age = age
        self.course = course

    # Method to display student details
    def display(self):

        # Display information of the current object
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("--------------------")


# Create the first object
# Constructor initializes Rohini's details
student1 = Student("Rohini", 23, "Python")

# Create the second object
# Constructor initializes Rahul's details
student2 = Student("Rahul", 24, "Java")

# Create the third object
# Constructor initializes Priya's details
student3 = Student("Priya", 22, "Data Science")


# Display details of all three objects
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
# Course: Java
# --------------------
# Student Name: Priya
# Age: 22
# Course: Data Science
# --------------------
