
# Program 170: Find LCM Using Recursion

# Define a recursive function to calculate GCD
def find_gcd(a, b):

    # Base condition:
    # When b becomes 0, return a
    if b == 0:
        return a

    # Recursive call using Euclidean Algorithm
    return find_gcd(b, a % b)


# Define a function to calculate LCM
def find_lcm(a, b):

    # If either number is 0, LCM is 0
    if a == 0 or b == 0:
        return 0

    # Find GCD using the recursive function
    gcd = find_gcd(abs(a), abs(b))

    # Calculate LCM using the formula
    lcm = abs(a * b) // gcd

    # Return the LCM
    return lcm


# Take first number from the user
num1 = int(input("Enter first number: "))

# Take second number from the user
num2 = int(input("Enter second number: "))

# Call the LCM function
result = find_lcm(num1, num2)

# Display the result
print("LCM:", result)


# Expected Output:
# Enter first number: 12
# Enter second number: 18
# LCM: 36
