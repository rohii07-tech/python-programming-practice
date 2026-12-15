# Program 13: Simple Calculator

# Step 1: Take two numbers from the user
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))

# Step 2: Ask the user to select an operator
operator = input("Enter operator (+, -, *, /): ")

# Step 3: Perform calculation based on the operator
# Logic:
# + means Addition       -> num1 + num2
# - means Subtraction    -> num1 - num2
# * means Multiplication -> num1 * num2
# / means Division       -> num1 / num2
#
# Check division by zero before performing division.

if operator == "+":
    result = num1 + num2
    print("Result =", result)

elif operator == "-":
    result = num1 - num2
    print("Result =", result)

elif operator == "*":
    result = num1 * num2
    print("Result =", result)

elif operator == "/":
    if num2 != 0:
        result = num1 / num2
        print("Result =", result)
    else:
        print("Division by zero is not possible")

else:
    print("Invalid operator")
