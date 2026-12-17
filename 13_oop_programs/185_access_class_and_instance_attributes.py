
# Program 185: Access Class and Instance Attributes Together

# Define a class named Student
class Student:

    # Class attribute
    # Shared by all Student objects
    college = "ABC College"

    # Constructor-like method to assign student details
    def set_details(self, name, age):

        # Instance attributes
        # Each object stores its own name and age
        self.name = name
        self.age = age

    # Method to display student details
    def display(self):

        # Display instance attributes
        print("Student Name:", self.name)
        print("Age:", self.age)

        # Display class attribute
        print("College Name:", Student.college)

        print("--------------------")


# Create three objects
student1 = Student()
student2 = Student()
student3 = Student()


# Assign different details to each object
student1.set_details("Rohini", 23)
student2.set_details("Rahul", 24)
student3.set_details("Priya", 22)


# Display details of all students
student1.display()
student2.display()
student3.display()


# Expected Output:
# Student Name: Rohini
# Age: 23
# College Name: ABC College
# --------------------
# Student Name: Rahul
# Age: 24
# College Name: ABC College
# --------------------
# Student Name: Priya
# Age: 22
# College Name: ABC College
# --------------------
