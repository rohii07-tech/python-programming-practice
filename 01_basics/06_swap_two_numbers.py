# Program 6: Swap Two Numbers

# Step 1: Take two numbers from the user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Step 2: Display numbers before swapping
print("Before Swapping:")
print("First Number =", num1)
print("Second Number =", num2)

# Step 3: Swap the numbers using a temporary variable
# Logic:
# temp = num1
# num1 = num2
# num2 = temp

temp = num1
num1 = num2
num2 = temp

# Step 4: Display numbers after swapping
print("After Swapping:")
print("First Number =", num1)
print("Second Number =", num2)
