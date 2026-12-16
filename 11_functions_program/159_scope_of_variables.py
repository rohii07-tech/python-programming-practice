
# Program 159: Scope of Variables

# Global scope
company = "ABC Technologies"


# Define an outer function
def outer_function():

    # Enclosing scope
    department = "Development"

    # Define an inner function
    def inner_function():

        # Local scope
        employee = "Rohini"

        # Access local variable
        print("Employee Name:", employee)

        # Access enclosing variable
        print("Department:", department)

        # Access global variable
        print("Company Name:", company)

        # Built-in function len()
        print("Employee Name Length:", len(employee))

    # Call inner function
    inner_function()


# Call outer function
outer_function()


# Expected Output:
# Employee Name: Rohini
# Department: Development
# Company Name: ABC Technologies
# Employee Name Length: 6
