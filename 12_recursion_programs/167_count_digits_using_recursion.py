
# Program 167: Count Digits Using Recursion

# Define a recursive function
def count_digits(number):

    # Base condition:
    # If the number becomes 0, no more digits remain
    if number == 0:
        return 0

    # Remove the last digit
    number = number // 10

    # Count 1 for the removed digit
    # Add it to the count of remaining digits
    return 1 + count_digits(number)


# Take input from the user
num = int(input("Enter a number: "))

# Convert negative numbers to positive
num = abs(num)

# Special condition:
# Zero contains exactly one digit
if num == 0:
    result = 1
else:
    # Call the recursive function
    result = count_digits(num)

# Display the total number of digits
print("Total Digits:", result)


# Expected Output:
# Enter a number: 12345
# Total Digits: 5
