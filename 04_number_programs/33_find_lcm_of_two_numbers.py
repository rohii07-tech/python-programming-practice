
# Program 33: Find LCM of Two Numbers

# Step 1: Take two numbers from the user
num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

# Step 2: Initialize LCM variable
lcm = max(num1, num2)

# Step 3: Find LCM using while loop
while True:

    # Formula: If both numbers are divisible by lcm,
    # then lcm is the common multiple
    if lcm % num1 == 0 and lcm % num2 == 0:
        break

    # Increase LCM by 1
    lcm = lcm + 1

# Step 4: Display the result
print("LCM =", lcm)
