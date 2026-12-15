
# Program 26: Print Prime Numbers from 1 to N

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Check each number from 2 to N
for i in range(2, num + 1):

    # Initialize flag for each number
    is_prime = True

    # Step 3: Check whether i is divisible by any number
    for j in range(2, i):

        # Formula: If i % j == 0, number is not prime
        if i % j == 0:
            is_prime = False
            break

    # Step 4: Print only prime numbers
    if is_prime:
        print(i, end=" ")
