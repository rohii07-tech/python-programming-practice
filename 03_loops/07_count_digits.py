# Program 7: Count Digits Using Loop

# Step 1: Take a number
num = int(input("Enter a number: "))

# Step 2: Convert negative number to positive
num = abs(num)

# Step 3: Initialize counter
count = 0

# Step 4: Count digits using while loop
# Logic:
# num // 10 removes the last digit.
# Repeat until num becomes 0.

if num == 0:
    count = 1
else:
    while num > 0:
        num = num // 10
        count = count + 1

# Step 5: Display count
print("Total digits =", count)
