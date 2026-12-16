  
# Program 160: Function with Docstrings


# Define a function to calculate the sum of two numbers
def calculate_sum(a, b):
    """
    This function accepts two numbers
    and returns their sum.
    """

    # Add the two numbers
    result = a + b

    # Return the calculated result
    return result


# Call the function
answer = calculate_sum(10, 20)

# Display the result
print("Sum:", answer)

# Display the function's docstring
print("\nFunction Documentation:")
print(calculate_sum.__doc__)


# Expected Output:
# Sum: 30
#
# Function Documentation:
#
#     This function accepts two numbers
#     and returns their sum.
