  
# Program 151: Return Multiple Values from a Function

# Define a function with two parameters
def calculate_numbers(a, b):

    # Calculate the sum of two numbers
    total = a + b

    # Calculate the difference of two numbers
    difference = a - b

    # Calculate the product of two numbers
    product = a * b

    # Return all three values together
    return total, difference, product


# Call the function and receive three returned values
sum_result, difference_result, product_result = calculate_numbers(20, 10)

# Display the returned results
print("Sum:", sum_result)
print("Difference:", difference_result)
print("Product:", product_result)

# Expected Output:
# Sum: 30
# Difference: 10
# Product: 200
