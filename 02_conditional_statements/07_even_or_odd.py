# Program 7: Check Even or Odd Number

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Check whether the number is divisible by 2
# Logic:
# If remainder is 0, the number is Even.
# Otherwise, the number is Odd.

if num % 2 == 0:
    print("The number is Even")
else:
    print("The number is Odd")
