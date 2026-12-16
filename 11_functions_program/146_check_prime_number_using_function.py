
# Program 146: Check Prime Number Using a Function

# Define a function that accepts one number
def check_prime(number):

    # Numbers less than or equal to 1 are not prime
    if number <= 1:
        return False

    # Check divisibility from 2 up to number - 1
    for i in range(2, number):

        # If the number is divisible by i, it is not prime
        if number % i == 0:
            return False

    # If no divisor is found, the number is prime
    return True


# Store the number to be checked
num = 7

# Call the function and store its returned result
result = check_prime(num)

# Display whether the number is prime or not
if result:
    print(num, "is a Prime Number")
else:
    print(num, "is Not a Prime Number")

# Expected Output:
# 7 is a Prime Number
