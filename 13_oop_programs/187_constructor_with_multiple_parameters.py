
# Program 187: Constructor with Multiple Parameters

# Define a class named Student
class Student:

    # Constructor with multiple parameters
    def __init__(self, name, age, course, city):

        # Initialize instance attributes
        self.name = name
        self.age = age
        self.course = course
        self.city = city

    # Method to display student details
    def display(self):

        # Display all student information
        print("Student Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("City:", self.city)
        print("--------------------")


# Create the first object with four values
student1 = Student("Rohini", 23, "Python", "Mumbai")

# Create the second object with four values
student2 = Student("Rahul", 24, "Java", "Pune")

# Create the third object with four values
student3 = Student("Priya", 22, "Data Science", "Delhi")


# Display details of all students
student1.display()
student2.display()
student3.display()


# Expected Output:
# Student Name: Rohini
# Age: 23
# Course: Python
# City: Mumbai
# --------------------
# Student Name: Rahul
# Age: 24
# Course: Java
# City: Pune
# --------------------
# Student Name: Priya
# Age: 22
# Course: Data Science
# City: Delhi
# --------------------
