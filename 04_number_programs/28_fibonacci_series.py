
# Program 28: Fibonacci Series

# Step 1: Take the number of terms from the user
num = int(input("Enter the number of terms: "))

# Step 2: Initialize the first two Fibonacci numbers
a = 0
b = 1

# Step 3: Check whether the number of terms is valid
if num <= 0:
    print("Please enter a positive number")

else:
    print("Fibonacci Series:")

    # Step 4: Generate Fibonacci series using for loop
    for i in range(num):

        # Print the current Fibonacci number
        print(a, end=" ")

        # Formula: Next Number = First Number + Second Number
        # Example: 0 + 1 = 1
        c = a + b

        # Update the first and second numbers
        a = b
        b = c
