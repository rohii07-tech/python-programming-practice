
# Program 27: Factorial of a Number

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Initialize factorial variable
fact = 1

# Step 3: Calculate factorial using for loop
if num < 0:
    print("Factorial is not defined for negative numbers")

else:
    for i in range(1, num + 1):

        # Formula: Factorial = Previous Factorial * Current Number
        # Example: 1 * 1 * 2 * 3 * 4 * 5 = 120
        fact = fact * i

    # Step 4: Display the result
    print("Factorial =", fact)
