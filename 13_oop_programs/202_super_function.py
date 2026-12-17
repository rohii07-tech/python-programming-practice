
# Program 202: Using super() in Python

# Create the parent class
class Person:

    # Define a parent class method
    def display(self):
        print("This is the Person class")


# Create the child class
class Student(Person):

    # Override the parent class method
    def display(self):

        # Call the parent class method using super()
        super().display()

        # Execute the child class method
        print("This is the Student class")


# Create an object of Student
student = Student()

# Call the display method
student.display()


# Expected Output:
# This is the Person class
# This is the Student class
