# Program 11: Check Leap Year

# Step 1: Take a year from the user
year = int(input("Enter a year: "))

# Step 2: Check whether the year is a leap year
# Logic:
# A year is a leap year if:
# 1. It is divisible by 400, OR
# 2. It is divisible by 4 but NOT divisible by 100.
#
# Formula:
# (year % 400 == 0) OR
# (year % 4 == 0 AND year % 100 != 0)

if year % 400 == 0:
    print("It is a Leap Year")

elif year % 4 == 0 and year % 100 != 0:
    print("It is a Leap Year")

else:
    print("It is not a Leap Year")
