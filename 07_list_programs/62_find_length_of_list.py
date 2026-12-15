
# Program 62: Find the Length of a List

# Create a list of numbers.
numbers = [10, 20, 30, 40, 50]

# Initialize a variable to count the elements.
count = 0

# Loop through each element in the list.
for number in numbers:

    # Increase the count by 1 for every element.
    count = count + 1

# Display the total number of elements.
print("Length of list:", count)

# Expected Output:
# Length of list: 5

# Another way using the built-in len() function:
print("Length using len():", len(numbers))

# Expected Output:
# Length using len(): 5
