
# Program 69: Count Even and Odd Numbers in a List

# Create a list containing numbers.
numbers = [10, 15, 20, 25, 30, 35]

# Initialize counters for even and odd numbers.
even_count = 0
odd_count = 0

# Loop through each number in the list.
for number in numbers:

    # Check whether the number is divisible by 2.
    # If remainder is 0, the number is even.
    if number % 2 == 0:

        # Increase the even counter by 1.
        even_count = even_count + 1

    else:

        # If the number is not even, it is odd.
        # Increase the odd counter by 1.
        odd_count = odd_count + 1

# Display the results.
print("Even numbers count:", even_count)
print("Odd numbers count:", odd_count)

# Expected Output:
# Even numbers count: 3
# Odd numbers count: 3
