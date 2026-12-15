# Program 2: Print Numbers from N to 1

# Step 1: Take the limit
n = int(input("Enter the limit: "))

# Step 2: Print numbers in reverse order
# Logic:
# range(n, 0, -1) decreases the number by 1 each time.

for i in range(n, 0, -1):
    print(i)
