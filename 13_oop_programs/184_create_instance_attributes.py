
# Program 184: Create Instance Attributes in Python

# Define a class named Student
class Student:

    # Define a method to assign student details
    def set_details(self, name, age):

        # Create instance attributes
        # self.name belongs to the current object
        self.name = name

        # self.age belongs to the current object
        self.age = age

    # Define a method to display student details
    def display(self):

        # Access instance attributes using self
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("--------------------")


# Create the first object
student1 = Student()

# Create the second object
student2 = Student()

# Create the third object
student3 = Student()


# Assign different details to each object
student1.set_details("Rohini", 23)
student2.set_details("Rahul", 24)
student3.set_details("Priya", 22)


# Display details of each object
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
