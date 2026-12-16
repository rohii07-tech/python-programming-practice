
# Program 171: Check Prime Number Using Recursion


# Define a recursive function to check prime numbers
def check_prime(number, divisor):

    # Base condition 1:
    # If divisor becomes greater than square root of number,
    # no divisor was found, so the number is prime
    if divisor * divisor > number:
        return True

    # Base condition 2:
    # If number is divisible by divisor,
    # the number is not prime
    if number % divisor == 0:
        return False

    # Recursive call:
    # Check the next divisor
    return check_prime(number, divisor + 1)


# Take input from the user
num = int(input("Enter a number: "))

# Numbers less than or equal to 1 are not prime
if num <= 1:
    print(num, "is not a Prime Number.")

else:
    # Start checking from divisor 2
    result = check_prime(num, 2)

    # Display the result
    if result:
        print(num, "is a Prime Number.")
    else:
        print(num, "is not a Prime Number.")


# Expected Output 1:
# Enter a number: 7
# 7 is a Prime Number.

# Expected Output 2:
# Enter a number: 9
# 9 is not a Prime Number.
