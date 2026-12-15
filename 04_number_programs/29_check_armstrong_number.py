
# Program 29: Check Armstrong Number

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Store the original number
original = num

# Step 3: Count the number of digits
digits = len(str(num))

# Step 4: Initialize sum variable
total = 0

# Step 5: Calculate Armstrong sum
while num > 0:

    # Formula: Extract the last digit
    # Example: 153 % 10 = 3
    digit = num % 10

    # Formula: Add digit raised to the power of total digits
    # Example: 3 ** 3 = 27
    total = total + (digit ** digits)

    # Remove the last digit
    num = num // 10

# Step 6: Compare original number with calculated sum
if original == total:
    print("Armstrong Number")
else:
    print("Not an Armstrong Number")
