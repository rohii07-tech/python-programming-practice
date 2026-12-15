
# Program 63: Pascal's Triangle

rows = 5

# Outer loop controls the number of rows.
for i in range(rows):

    # Formula: spaces = rows - i - 1
    # Leading spaces decrease in every row.
    print("  " * (rows - i - 1), end="")

    # Every row starts with the number 1.
    num = 1

    # Inner loop prints the numbers in the current row.
    for j in range(i + 1):

        # Print the current number.
        print(num, end="   ")

        # Formula to calculate the next Pascal's Triangle number:
        # next_num = current_num * (row_index - column_index)
        #            // (column_index + 1)
        #
        # This calculates the next value without using factorials.
        num = num * (i - j) // (j + 1)

    # Move to the next line after completing each row.
    print()

# Expected Output:
#         1
#       1   1
#     1   2   1
#   1   3   3   1
# 1   4   6   4   1
