
# Program 200: Hybrid Inheritance

# Create the base parent class
class Person:

    def show_person(self):
        print("This is a person")


# Create Student class inheriting Person
class Student(Person):

    def show_student(self):
        print("This person is a student")


# Create Employee class inheriting Person
class Employee(Person):

    def show_employee(self):
        print("This person is an employee")


# Create TeachingAssistant class inheriting both Student and Employee
class TeachingAssistant(Student, Employee):

    def show_role(self):
        print("This person is a teaching assistant")


# Create an object of TeachingAssistant
ta = TeachingAssistant()

# Call the Person class method
ta.show_person()

# Call the Student class method
ta.show_student()

# Call the Employee class method
ta.show_employee()

# Call the TeachingAssistant class method
ta.show_role()


# Expected Output:
# This is a person
# This person is a student
# This person is an employee
# This person is a teaching assistant
