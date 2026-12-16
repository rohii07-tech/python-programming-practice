
# Program 142: Function with Arbitrary Positional Arguments (*args)

# Define a function using *args
# *args allows the function to accept multiple positional arguments
def calculate_sum(*numbers):

    # Create a variable to store the total
    total = 0

    # Loop through each number received by the function
    for number in numbers:

        # Add the current number to the total
        total = total + number

    # Display the total sum
    print("Sum:", total)

# Call the function with three arguments
calculate_sum(10, 20, 30)

# Call the same function with five arguments
calculate_sum(5, 10, 15, 20, 25)

# Expected Output:
# Sum: 60
# Sum: 75
