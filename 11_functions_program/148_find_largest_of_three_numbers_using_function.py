
# Program 148: Find Largest of Three Numbers Using a Function

# Define a function that accepts three parameters
def find_largest(a, b, c):

    # Check whether a is greater than or equal to both b and c
    if a >= b and a >= c:

        # Return a if it is the largest
        return a

    # Check whether b is greater than or equal to both a and c
    elif b >= a and b >= c:

        # Return b if it is the largest
        return b

    else:

        # If neither a nor b is the largest, return c
        return c


# Store three numbers
num1 = 25
num2 = 80
num3 = 45

# Call the function and store the returned result
largest = find_largest(num1, num2, num3)

# Display the largest number
print("Largest Number:", largest)

# Expected Output:
# Largest Number: 80
