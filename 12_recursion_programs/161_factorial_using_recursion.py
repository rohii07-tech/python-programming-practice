
# Program 161: Find Factorial Using Recursion

# Define a recursive function
def factorial(number):

    # Base condition:
    # If number is 0 or 1, return 1
    # This stops the recursive function
    if number == 0 or number == 1:
        return 1

    # Recursive call:
    # Multiply the current number by
    # the factorial of the previous number
    return number * factorial(number - 1)


# Take input from the user
num = int(input("Enter a number: "))

# Check for negative numbers
if num < 0:
    print("Factorial is not defined for negative numbers.")

else:
    # Call the recursive function
    result = factorial(num)

    # Display the factorial
    print("Factorial of", num, "is:", result)


# Expected Output:
# Enter a number: 5
# Factorial of 5 is: 120
