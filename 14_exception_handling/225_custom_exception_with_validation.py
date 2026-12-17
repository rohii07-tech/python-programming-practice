
# Program 225: Custom Exception Class with Validation

# Create a custom exception class
class InvalidSalaryError(Exception):

    # Constructor to accept the error message
    def __init__(self, message):

        # Pass the message to the parent Exception class
        super().__init__(message)


# Create a function to validate salary
def validate_salary(salary):

    # Check whether salary is zero or negative
    if salary <= 0:

        # Raise the custom exception
        raise InvalidSalaryError(
            "Salary must be greater than zero."
        )

    # Return salary if validation succeeds
    return salary


try:

    # Ask the user to enter employee salary
    salary = float(input("Enter employee salary: "))

    # Call the validation function
    valid_salary = validate_salary(salary)

    # Display valid salary
    print("Valid Salary:", valid_salary)

    # Display success message
    print("Salary validation successful!")

# Handle our custom exception
except InvalidSalaryError as e:

    # Display custom error message
    print("Validation Error:", e)

# Handle invalid numeric input
except ValueError:

    print("Error: Please enter a valid salary.")

# Expected Output 1:
# Enter employee salary: 25000
# Valid Salary: 25000.0
# Salary validation successful!

# Expected Output 2:
# Enter employee salary: 0
# Validation Error: Salary must be greater than zero.

# Expected Output 3:
# Enter employee salary: -5000
# Validation Error: Salary must be greater than zero.

# Expected Output 4:
# Enter employee salary: abc
# Error: Please enter a valid salary.
