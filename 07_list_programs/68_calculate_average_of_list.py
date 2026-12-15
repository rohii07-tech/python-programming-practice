
# Program 68: Calculate the Average of List Elements

# Create a list containing numbers.
numbers = [10, 20, 30, 40, 50]

# Initialize total to calculate the sum.
total = 0

# Initialize count to count the elements.
count = 0

# Loop through each number in the list.
for number in numbers:

    # Add the current number to total.
    total = total + number

    # Increase count by 1 for each element.
    count = count + 1

# Check whether the list contains elements.
if count == 0:
    print("The list is empty.")

else:
    # Formula:
    # Average = Sum of elements / Number of elements

    average = total / count

    # Display the sum, count, and average.
    print("Sum:", total)
    print("Count:", count)
    print("Average:", average)

# Expected Output:
# Sum: 150
# Count: 5
# Average: 30.0
