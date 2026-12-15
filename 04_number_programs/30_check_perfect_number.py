
# Program 30: Check Perfect Number

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Initialize sum variable
total = 0

# Step 3: Find the proper divisors of the number
for i in range(1, num):

    # Formula: If num % i == 0, i is a divisor of num
    if num % i == 0:

        # Add the divisor to total
        total = total + i

# Step 4: Check whether the sum equals the original number
if num > 0 and total == num:
    print("Perfect Number")
else:
    print("Not a Perfect Number")
