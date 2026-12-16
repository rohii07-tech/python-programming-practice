
# Program 164: Find Power of a Number Using Recursion

# Define a recursive function
def calculate_power(base, exponent):

    # Base condition:
    # Any number raised to power 0 is 1
    if exponent == 0:
        return 1

    # Recursive call:
    # Multiply the base by the result of
    # the same function with exponent reduced by 1
    return base * calculate_power(base, exponent - 1)


# Take base input from the user
base = int(input("Enter the base number: "))

# Take exponent input from the user
exponent = int(input("Enter the exponent: "))

# Check whether the exponent is negative
if exponent < 0:
    print("Please enter a non-negative exponent.")

else:
    # Call the recursive function
    result = calculate_power(base, exponent)

    # Display the result
    print("Result:", result)


# Expected Output:
# Enter the base number: 2
# Enter the exponent: 4
# Result: 16
