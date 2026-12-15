
# Program 25: Check Prime Number

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Initialize a flag variable
is_prime = True

# Step 3: Check whether the number is prime
if num <= 1:
    is_prime = False

else:
    # Check divisibility from 2 to num - 1
    for i in range(2, num):

        # Formula: If num % i == 0,
        # the number is completely divisible by i
        if num % i == 0:
            is_prime = False
            break

# Step 4: Display the result
if is_prime:
    print("Prime Number")
else:
    print("Not a Prime Number")
