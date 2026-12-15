  
# Program 16: Count Digits in a Number

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Initialize the counter
count = 0

# Step 3: Count the digits using while loop
while num > 0:

    # Formula: Remove the last digit using floor division
    # Example: 12345 // 10 = 1234
    num = num // 10

    # Increase the digit counter by 1
    count = count + 1

# Step 4: Display the result
print("Total number of digits:", count)
