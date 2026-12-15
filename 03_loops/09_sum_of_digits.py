# Program 9: Sum of Digits Using Loop

# Step 1: Take a number
num = int(input("Enter a number: "))

# Step 2: Convert negative number to positive
num = abs(num)

# Step 3: Initialize sum
total = 0

# Step 4: Calculate sum of digits
# Formula:
# last_digit = num % 10
# total = total + last_digit
# num = num // 10

while num > 0:
    last_digit = num % 10
    total = total + last_digit
    num = num // 10

# Step 5: Display result
print("Sum of Digits =", total)
