
# Program 193: Create a Class Method Using @classmethod

# Define a class named Student
class Student:

    # Class attribute shared by all objects
    college = "ABC College"

    # Define a class method
    @classmethod
    def display_college(cls):

        # Access class attribute using cls
        print("College Name:", cls.college)


# Call the class method using the class name
Student.display_college()


# Expected Output:
# College Name: ABC College
