
# Program 23: Sum of First N Natural Numbers

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Initialize sum variable
total = 0

# Step 3: Calculate the sum using for loop
for i in range(1, num + 1):

    # Add each number to total
    total = total + i

# Step 4: Display the result
print("Sum of natural numbers =", total)
