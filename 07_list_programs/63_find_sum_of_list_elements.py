
# Program 63: Find the Sum of List Elements

# Create a list containing numbers.
numbers = [10, 20, 30, 40, 50]

# Initialize total with 0.
total = 0

# Loop through each element in the list.
for number in numbers:

    # Add the current number to total.
    # Formula: total = previous total + current number
    total = total + number

# Display the final sum.
print("Sum of list elements:", total)

# Expected Output:
# Sum of list elements: 150

# Another way using the built-in sum() function.
print("Sum using sum():", sum(numbers))

# Expected Output:
# Sum using sum(): 150
