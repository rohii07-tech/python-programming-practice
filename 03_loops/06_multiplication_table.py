# Program 6: Multiplication Table

# Step 1: Take a number
num = int(input("Enter a number: "))

# Step 2: Print multiplication table
# Formula: Result = Number * Multiplier
# The loop runs from 1 to 10.

for i in range(1, 11):
    print(num, "x", i, "=", num * i)
