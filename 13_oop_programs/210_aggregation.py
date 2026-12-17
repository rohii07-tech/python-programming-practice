
# Program 210: Aggregation in Python

# Create an Employee class
class Employee:

    # Constructor
    def __init__(self, name, salary):

        # Initialize employee attributes
        self.name = name
        self.salary = salary


# Create a Department class
class Department:

    # Constructor accepts an existing Employee object
    def __init__(self, department_name, employee):

        # Store department name
        self.department_name = department_name

        # Store the Employee object
        self.employee = employee

    # Method to display employee details
    def display_details(self):

        print("Department:", self.department_name)

        # Access Employee object attributes
        print("Employee Name:", self.employee.name)
        print("Employee Salary:", self.employee.salary)


# Create an Employee object independently
emp = Employee("Rahul", 40000)

# Pass the existing Employee object to Department
dept = Department("IT", emp)

# Display department and employee details
dept.display_details()


# Expected Output:
# Department: IT
# Employee Name: Rahul
# Employee Salary: 40000
