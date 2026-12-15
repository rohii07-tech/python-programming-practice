
# Program 31: Check Strong Number

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Store the original number
original = num

# Step 3: Initialize sum variable
total = 0

# Step 4: Calculate factorial of each digit
while num > 0:

    # Formula: Extract the last digit
    # Example: 145 % 10 = 5
    digit = num % 10

    # Initialize factorial variable
    fact = 1

    # Calculate factorial of the extracted digit
    for i in range(1, digit + 1):

        # Formula: Factorial = Previous Factorial * Current Number
        fact = fact * i

    # Add digit factorial to total
    total = total + fact

    # Remove the last digit
    num = num // 10

# Step 5: Compare total with original number
if original == total:
    print("Strong Number")
else:
    print("Not a Strong Number")
