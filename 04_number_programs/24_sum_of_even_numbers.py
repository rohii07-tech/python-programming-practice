
# Program 24: Sum of Even Numbers from 1 to N

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Initialize sum variable
total = 0

# Step 3: Find even numbers using for loop
for i in range(1, num + 1):

    # Formula: Even numbers are divisible by 2
    # If remainder is 0, the number is even
    if i % 2 == 0:

        # Add even number to total
        total = total + i

# Step 4: Display the result
print("Sum of even numbers =", total)
