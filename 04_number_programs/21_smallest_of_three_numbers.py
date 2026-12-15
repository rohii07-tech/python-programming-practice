
# Program 21: Find the Smallest of Three Numbers

# Step 1: Take three numbers from the user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

# Step 2: Compare the three numbers

# Check whether num1 is the smallest
if num1 <= num2 and num1 <= num3:
    print("Smallest number =", num1)

# Check whether num2 is the smallest
elif num2 <= num1 and num2 <= num3:
    print("Smallest number =", num2)

# Otherwise, num3 is the smallest
else:
    print("Smallest number =", num3)
