
# Program 32: Find GCD of Two Numbers

# Step 1: Take two numbers from the user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Step 2: Initialize GCD variable
gcd = 1

# Step 3: Find the smaller number
smallest = min(num1, num2)

# Step 4: Check common divisors
for i in range(1, smallest + 1):

    # Formula: If both numbers are divisible by i,
    # then i is a common divisor
    if num1 % i == 0 and num2 % i == 0:
        gcd = i

# Step 5: Display the result
print("GCD =", gcd)
