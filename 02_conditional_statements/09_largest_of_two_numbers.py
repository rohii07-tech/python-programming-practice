  # Program 9: Find Largest of Two Numbers

# Step 1: Take two numbers from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Step 2: Compare both numbers
# Logic:
# If num1 > num2, then num1 is the largest.
# If num2 > num1, then num2 is the largest.
# Otherwise, both numbers are equal.

if num1 > num2:
    print("First number is the largest")

elif num2 > num1:
    print("Second number is the largest")

else:
    print("Both numbers are equal")
