
# Program 156: Use filter() with a Function

# Create a list containing numbers
numbers = [10, 15, 20, 25, 30, 35, 40]

# Display the original list
print("Original List:", numbers)


# Define a function to check even numbers
def check_even(number):

    # Return True if the number is divisible by 2
    # Otherwise, return False
    return number % 2 == 0


# Use filter() to select only even numbers
# check_even() is applied to each element in the list
even_numbers = filter(check_even, numbers)

# Convert the filter object into a list
result = list(even_numbers)

# Display the even numbers
print("Even Numbers:", result)


# Expected Output:
# Original List: [10, 15, 20, 25, 30, 35, 40]
# Even Numbers: [10, 20, 30, 40]
