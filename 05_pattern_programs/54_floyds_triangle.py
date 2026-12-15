
# Program 54: Floyd's Triangle

rows = 5

# Initialize the number that will be printed.
num = 1

# Outer loop controls the number of rows.
for i in range(1, rows + 1):

    # Inner loop prints numbers in the current row.
    # Each row contains as many numbers as its row number.
    for j in range(1, i + 1):

        # Print the current number.
        print(num, end=" ")

        # Increase the number by 1 for the next position.
        num = num + 1

    # Move to the next line after completing each row.
    print()

# Expected Output:
# 1
# 2 3
# 4 5 6
# 7 8 9 10
# 11 12 13 14 15
