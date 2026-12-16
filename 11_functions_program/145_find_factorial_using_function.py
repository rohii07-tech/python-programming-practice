
# Program 145: Find Factorial Using a Function

# Define a function that accepts one parameter
def factorial(number):

    # Initialize factorial with 1
    # We use 1 because multiplication by 1 does not change the result
    fact = 1

    # Loop from 1 to the given number
    # range(1, number + 1) includes the given number
    for i in range(1, number + 1):

        # Multiply the current factorial by i
        fact = fact * i

    # Return the final factorial result
    return fact

# Store the number
num = 5

# Call the function and store its returned result
result = factorial(num)

# Display the factorial
print("Factorial of", num, "is:", result)

# Expected Output:
# Factorial of 5 is: 120
