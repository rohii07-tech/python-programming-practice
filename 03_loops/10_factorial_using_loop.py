# Program 10: Factorial Using Loop

# Step 1: Take a number
num = int(input("Enter a number: "))

# Step 2: Initialize factorial
# Factorial starts with 1 because 1 is the
# multiplication identity.

fact = 1

# Step 3: Calculate factorial
# Formula:
# fact = fact * i
# Multiply all numbers from 1 to num.

if num < 0:
    print("Factorial is not defined for negative numbers")
else:
    for i in range(1, num + 1):
        fact = fact * i

    # Step 4: Display result
    print("Factorial =", fact)
