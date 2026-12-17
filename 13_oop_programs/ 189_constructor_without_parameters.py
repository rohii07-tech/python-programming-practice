
# Program 189: Constructor Without Parameters

# Define a class named Student
class Student:

    # Constructor without additional parameters
    def __init__(self):

        # Initialize instance attributes with default values
        self.name = "Rohini"
        self.age = 23
        self.course = "Python Programming"

    # Define a method to display student details
    def display(self):

        # Display the values initialized by the constructor
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)


# Create an object of Student class
# Constructor automatically executes during object creation
student1 = Student()

# Call the display method
student1.display()


# Expected Output:
# Student Name: Rohini
# Age: 23
# Course: Python Programming
