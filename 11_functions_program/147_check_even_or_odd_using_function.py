
# Program 147: Check Even or Odd Using a Function

# Define a function that accepts one parameter
def check_even_odd(number):

    # Check whether the number is divisible by 2
    if number % 2 == 0:

        # Return Even if the remainder is zero
        return "Even"

    else:

        # Return Odd if the remainder is not zero
        return "Odd"


# Store the number to be checked
num = 15

# Call the function and store the returned result
result = check_even_odd(num)

# Display the result
print(num, "is an", result, "number" if result == "Even" else "number")

# Expected Output:
# 15 is an Odd number
