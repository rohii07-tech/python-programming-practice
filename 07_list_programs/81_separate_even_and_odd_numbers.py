# Program 81: Separate Even and Odd Numbers in a List

# Create a list containing even and odd numbers
numbers = [10, 15, 20, 25, 30, 35, 40]

# Create an empty list to store even numbers
even_numbers = []

# Create an empty list to store odd numbers
odd_numbers = []

# Display the original list
print("Original List:", numbers)

# Check each number in the list
for num in numbers:

    # Formula: A number is even if the remainder after division by 2 is 0
    if num % 2 == 0:

        # Add the even number to the even_numbers list
        even_numbers.append(num)

    else:

        # Add the odd number to the odd_numbers list
        odd_numbers.append(num)

# Display both result lists
print("Even Numbers:", even_numbers)
print("Odd Numbers:", odd_numbers)


# Expected Output:
# Original List: [10, 15, 20, 25, 30, 35, 40]
# Even Numbers: [10, 20, 30, 40]
# Odd Numbers: [15, 25, 35]
