
# Program 17: Reverse a Number

# Step 1: Take a number from the user
num = int(input("Enter a number: "))

# Step 2: Initialize reverse variable
reverse = 0

# Step 3: Reverse the number using while loop
while num > 0:

    # Formula: Get the last digit
    # Example: 12345 % 10 = 5
    digit = num % 10

    # Formula: Add digit to the reversed number
    # Example: 0 * 10 + 5 = 5
    reverse = reverse * 10 + digit

    # Formula: Remove the last digit
    # Example: 12345 // 10 = 1234
    num = num // 10

# Step 4: Display the result
print("Reversed number:", reverse)
