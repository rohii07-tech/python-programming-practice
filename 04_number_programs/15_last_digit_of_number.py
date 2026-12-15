# Program 15: Find the Last Digit of a Number

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Find the last digit
# Formula: Last Digit = Number % 10
# Example: 12345 % 10 = 5

last_digit = abs(num) % 10

# Step 3: Display the result
print("Last digit =", last_digit)
