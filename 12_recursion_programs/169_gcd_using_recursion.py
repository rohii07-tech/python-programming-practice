
# Program 169: Find GCD Using Recursion

# Define a recursive function
def find_gcd(a, b):

    # Base condition:
    # When b becomes 0, return a
    if b == 0:
        return a

    # Recursive call:
    # Replace a with b
    # Replace b with the remainder of a divided by b
    return find_gcd(b, a % b)


# Take first number from the user
num1 = int(input("Enter first number: "))

# Take second number from the user
num2 = int(input("Enter second number: "))

# Convert numbers to positive values
num1 = abs(num1)
num2 = abs(num2)

# Check whether both numbers are zero
if num1 == 0 and num2 == 0:
    print("GCD is not defined for both numbers being zero.")

else:
    # Call the recursive function
    result = find_gcd(num1, num2)

    # Display the GCD
    print("GCD:", result)


# Expected Output:
# Enter first number: 12
# Enter second number: 18
# GCD: 6
