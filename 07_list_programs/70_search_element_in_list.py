
# Program 70: Search for an Element in a List

# Create a list containing numbers.
numbers = [10, 20, 30, 40, 50]

# Take the number to search from the user.
search = int(input("Enter the number to search: "))

# Initialize a variable to track whether the element is found.
found = False

# Loop through each number in the list.
for number in numbers:

    # Compare the current number with the search value.
    if number == search:

        # If both values match, update found to True.
        found = True

        # Stop the loop because the element is found.
        break

# Check the final value of found.
if found:
    print("Element found!")

else:
    print("Element not found.")

# Expected Output 1:
# Enter the number to search: 30
# Element found!

# Expected Output 2:
# Enter the number to search: 90
# Element not found!
