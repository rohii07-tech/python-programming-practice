# Program 12: Check Divisibility of a Number

# Step 1: Take two numbers from the user
num = int(input("Enter a number: "))
divisor = int(input("Enter divisor: "))

# Step 2: Check whether the divisor is zero
# Logic:
# A number cannot be divided by zero.

if divisor == 0:
    print("Division by zero is not possible")

else:
    # Step 3: Check divisibility
    # Formula:
    # If num % divisor == 0, the number is divisible.
    # Otherwise, it is not divisible.

    if num % divisor == 0:
        print("The number is divisible")
    else:
        print("The number is not divisible")
