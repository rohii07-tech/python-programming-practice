
# Program 205: Getters and Setters

# Create a class named Employee
class Employee:

    # Constructor
    def __init__(self, salary):

        # Initialize private attribute
        self.__salary = salary

    # Getter method
    def get_salary(self):

        # Return the private salary
        return self.__salary

    # Setter method
    def set_salary(self, new_salary):

        # Validate the new salary
        if new_salary > 0:

            # Update the private salary
            self.__salary = new_salary

            print("Salary updated successfully")

        else:
            print("Invalid salary amount")


# Create an Employee object
emp = Employee(30000)

# Get and display the original salary
print("Original Salary:", emp.get_salary())

# Update the salary using setter
emp.set_salary(40000)

# Get and display the updated salary
print("Updated Salary:", emp.get_salary())

# Try to set an invalid salary
emp.set_salary(-5000)


# Expected Output:
# Original Salary: 30000
# Salary updated successfully
# Updated Salary: 40000
# Invalid salary amount
