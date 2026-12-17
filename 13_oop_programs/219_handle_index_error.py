
# Program 219: Handle IndexError in Python

# Create a list of numbers
numbers = [10, 20, 30, 40, 50]

try:

    # Display the list
    print("List:", numbers)

    # Ask the user to enter an index
    index = int(input("Enter an index: "))

    # Access the element at the given index
    element = numbers[index]

    # Display the selected element
    print("Element:", element)

# Handle invalid list index
except IndexError:

    # Display an error message
    print("Error: List index is out of range.")

# Handle invalid index input
except ValueError:

    # Display an error message
    print("Error: Please enter a valid integer index.")

# Expected Output 1:
# List: [10, 20, 30, 40, 50]
# Enter an index: 2
# Element: 30

# Expected Output 2:
# List: [10, 20, 30, 40, 50]
# Enter an index: 8
# Error: List index is out of range.

# Expected Output 3:
# List: [10, 20, 30, 40, 50]
# Enter an index: abc
# Error: Please enter a valid integer index.
