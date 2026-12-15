# Program 4: Print Odd Numbers from 1 to N

# Step 1: Take the limit
n = int(input("Enter the limit: "))

# Step 2: Print odd numbers
# Formula: number % 2 != 0
# If the remainder is not 0, the number is odd.

for i in range(1, n + 1):
    if i % 2 != 0:
        print(i)
