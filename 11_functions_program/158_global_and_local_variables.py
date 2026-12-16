
# Program 158: Global and Local Variables

# Create a global variable outside the function
company = "OpenAI"


# Define a function
def display_employee():

    # Create a local variable inside the function
    employee = "Rohini"

    # Access the global variable inside the function
    print("Company Name:", company)

    # Access the local variable inside the function
    print("Employee Name:", employee)


# Call the function
display_employee()

# Access the global variable outside the function
print("Global Variable:", company)


# Expected Output:
# Company Name: OpenAI
# Employee Name: Rohini
# Global Variable: OpenAI
