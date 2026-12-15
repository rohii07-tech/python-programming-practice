
# Program 20: Find the Largest of Three Numbers

# Step 1: Take three numbers from the user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))
num3 = int(input("Enter third number: "))

# Step 2: Compare the three numbers

# Formula: If num1 is greater than or equal to
# both num2 and num3, num1 is the largest

if num1 >= num2 and num1 >= num3:
    print("Largest number =", num1)

# Check whether num2 is the largest
elif num2 >= num1 and num2 >= num3:
    print("Largest number =", num2)

# Otherwise, num3 is the largest
else:
    print("Largest number =", num3)
