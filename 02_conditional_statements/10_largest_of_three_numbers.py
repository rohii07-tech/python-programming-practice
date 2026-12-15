# Program 10: Find Largest of Three Numbers

# Step 1: Take three numbers from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
num3 = float(input("Enter third number: "))

# Step 2: Compare all three numbers
# Logic:
# If num1 is greater than or equal to num2
# and num3, then num1 is the largest.
# Otherwise, check whether num2 is the largest.
# If neither condition is true, num3 is the largest.

if num1 >= num2 and num1 >= num3:
    print("First number is the largest")

elif num2 >= num1 and num2 >= num3:
    print("Second number is the largest")

else:
    print("Third number is the largest")
