
# Program 153: Recursive Function Basics

# Define a recursive function
def countdown(number):

    # Base condition:
    # When number becomes 0, stop calling the function
    if number == 0:

        # Display the final message
        print("Done!")

        # Stop the function
        return

    # Display the current number
    print(number)

    # Recursive call:
    # Call the same function with number reduced by 1
    countdown(number - 1)


# Store the starting number
num = 5

# Call the recursive function
countdown(num)

# Expected Output:
# 5
# 4
# 3
# 2
# 1
# Done!
