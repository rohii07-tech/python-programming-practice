

# Program 18: Check Palindrome Number

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Store the original number
original = num

# Step 3: Initialize reverse variable
reverse = 0

# Step 4: Reverse the number using while loop
while num > 0:

    # Formula: Extract the last digit
    # Example: 121 % 10 = 1
    digit = num % 10

    # Formula: Build the reversed number
    # Example: 0 * 10 + 1 = 1
    reverse = reverse * 10 + digit

    # Formula: Remove the last digit
    # Example: 121 // 10 = 12
    num = num // 10

# Step 5: Compare original and reversed numbers
if original == reverse:
    print("Palindrome Number")
else:
    print("Not a Palindrome Number")
