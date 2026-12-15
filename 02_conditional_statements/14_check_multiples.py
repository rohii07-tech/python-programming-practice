# Program 14: Check Multiples of a Number

# Step 1: Take two numbers from the user
num = int(input("Enter a number: "))
multiple = int(input("Enter the number to check: "))

# Step 2: Check whether the second number is a multiple of the first
# Logic:
# Formula: multiple % num == 0
# If the remainder is 0, it is a multiple.
# Otherwise, it is not a multiple.
#
# A number cannot be used as a divisor if it is zero.

if num == 0:
    print("Cannot check multiples of zero using this formula")

elif multiple % num == 0:
    print(multiple, "is a multiple of", num)

else:
    print(multiple, "is not a multiple of", num)
