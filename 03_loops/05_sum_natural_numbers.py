# Program 5: Sum of Natural Numbers

# Step 1: Take the limit
n = int(input("Enter the limit: "))

# Step 2: Initialize total
total = 0

# Step 3: Add natural numbers
# Formula: total = total + i
# Each number is added to the previous total.

for i in range(1, n + 1):
    total = total + i

# Step 4: Display the result
print("Sum of Natural Numbers =", total)
