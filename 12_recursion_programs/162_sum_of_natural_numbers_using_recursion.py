
# Program 162: Find Sum of Natural Numbers Using Recursion

# Define a recursive function
def calculate_sum(number):

    # Base condition:
    # If number is 0, return 0
    # This stops the recursive calls
    if number == 0:
        return 0

    # Recursive call:
    # Add the current number to the sum
    # of all natural numbers before it
    return number + calculate_sum(number - 1)


# Take input from the user
num = int(input("Enter a positive number: "))

# Check whether the number is negative
if num < 0:
    print("Please enter a positive number.")

else:
    # Call the recursive function
    result = calculate_sum(num)

    # Display the final sum
    print("Sum of natural numbers:", result)


# Expected Output:
# Enter a positive number: 5
# Sum of natural numbers: 15
