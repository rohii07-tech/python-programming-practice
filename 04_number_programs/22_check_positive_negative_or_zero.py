
# Program 22: Check Positive, Negative or Zero

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Check whether the number is positive, negative or zero

# Condition 1: Number greater than 0 is positive
if num > 0:
    print("Positive Number")

# Condition 2: Number less than 0 is negative
elif num < 0:
    print("Negative Number")

# Condition 3: If neither condition is true, number is zero
else:
    print("Zero")
