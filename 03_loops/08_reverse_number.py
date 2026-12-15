# Program 8: Reverse a Number Using Loop

# Step 1: Take a number
num = int(input("Enter a number: "))

# Step 2: Store the sign and work with positive value
sign = -1 if num < 0 else 1
num = abs(num)

# Step 3: Initialize reverse
reverse = 0

# Step 4: Reverse the number
# Formula:
# last_digit = num % 10
# reverse = reverse * 10 + last_digit
# num = num // 10

while num > 0:
    last_digit = num % 10
    reverse = reverse * 10 + last_digit
    num = num // 10

# Step 5: Display result
print("Reversed Number =", reverse * sign)
