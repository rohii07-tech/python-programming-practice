# Program 3: Print Even Numbers from 1 to N

# Step 1: Take the limit
n = int(input("Enter the limit: "))

# Step 2: Print even numbers
# Formula: number % 2 == 0
# If the remainder is 0, the number is even.

for i in range(1, n + 1):
    if i % 2 == 0:
        print(i)
