
# Program 191: Create an Instance Method in Python

# Define a class named Student
class Student:

    # Constructor to initialize student details
    def __init__(self, name, age):

        # Initialize instance attributes
        self.name = name
        self.age = age

    # Instance method
    # self refers to the current object
    def display(self):

        # Access instance attributes using self
        print("Student Name:", self.name)
        print("Age:", self.age)


# Create the first object
student1 = Student("Rohini", 23)

# Create the second object
student2 = Student("Rahul", 24)


# Call the instance method using each object
student1.display()

print("--------------------")

student2.display()


# Expected Output:
# Student Name: Rohini
# Age: 23
# --------------------
# Student Name: Rahul
# Age: 24
