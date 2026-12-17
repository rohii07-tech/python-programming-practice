
# Program 203: Constructor Overriding

# Create the parent class
class Person:

    # Parent class constructor
    def __init__(self, name):

        # Initialize the name attribute
        self.name = name

        print("Person constructor called")


# Create the child class
class Student(Person):

    # Override the parent class constructor
    def __init__(self, name, course):

        # Call the parent class constructor
        super().__init__(name)

        # Initialize the child class attribute
        self.course = course

        print("Student constructor called")


# Create an object of Student
student = Student("Rahul", "Python")

# Display object attributes
print("Student Name:", student.name)
print("Student Course:", student.course)


# Expected Output:
# Person constructor called
# Student constructor called
# Student Name: Rahul
# Student Course: Python
