
# Program 182: Create Multiple Objects of a Class

# Define a class named Student
class Student:

    # Define a method to display student details
    def display(self, name, age, course):

        # Print the details received through parameters
        print("Student Name:", name)
        print("Age:", age)
        print("Course:", course)
        print("--------------------")


# Create the first object
student1 = Student()

# Create the second object
student2 = Student()

# Create the third object
student3 = Student()


# Call the display method using the first object
student1.display("Rohini", 23, "Python")

# Call the display method using the second object
student2.display("Rahul", 24, "Java")

# Call the display method using the third object
student3.display("Priya", 22, "Data Science")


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
