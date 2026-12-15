# Program 8: Check Positive, Negative or Zero

# Step 1: Take a number from the user
num = float(input("Enter a number: "))

# Step 2: Check whether the number is positive, negative or zero
# Logic:
# If number > 0, it is Positive.
# If number < 0, it is Negative.
# If number == 0, it is Zero.

if num > 0:
    print("The number is Positive")

elif num < 0:
    print("The number is Negative")

else:
    print("The number is Zero")
