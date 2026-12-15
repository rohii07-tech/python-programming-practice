# Program 85: Find the Missing Number in a List

# Create a list containing numbers from 1 to 6
# Number 4 is missing
numbers = [1, 2, 3, 5, 6]

# Find the total number of elements expected in the sequence
n = 6

# Display the original list
print("Original List:", numbers)

# Formula to calculate the sum of numbers from 1 to n:
# Sum = n * (n + 1) / 2
expected_sum = n * (n + 1) // 2

# Calculate the sum of numbers present in the list
actual_sum = sum(numbers)

# Subtract actual sum from expected sum
# The difference gives the missing number
missing_number = expected_sum - actual_sum

# Display the missing number
print("Missing Number:", missing_number)


# Expected Output:
# Original List: [1, 2, 3, 5, 6]
# Missing Number: 4
