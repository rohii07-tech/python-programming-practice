
# Program 163: Find Fibonacci Number Using Recursion

# Define a recursive function
def fibonacci(number):

    # Base condition 1:
    # If number is 0, return 0
    if number == 0:
        return 0

    # Base condition 2:
    # If number is 1, return 1
    if number == 1:
        return 1

    # Recursive call:
    # Add the previous two Fibonacci numbers
    return fibonacci(number - 1) + fibonacci(number - 2)


# Take input from the user
num = int(input("Enter the number of terms: "))

# Check whether the number of terms is valid
if num <= 0:
    print("Please enter a positive number.")

else:
    print("Fibonacci Series:")

    # Loop through the required number of terms
    for i in range(num):

        # Call the recursive function for each position
        print(fibonacci(i), end=" ")


# Expected Output:
# Enter the number of terms: 7
# Fibonacci Series:
# 0 1 1 2 3 5 8
