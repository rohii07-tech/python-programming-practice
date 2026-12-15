
# Program 55: Inverted Number Triangle Pattern

rows = 5

# Outer loop controls the number of rows.
# It starts from 5 and decreases to 1.
for i in range(rows, 0, -1):

    # Inner loop prints numbers from 1 up to the current row number.
    for j in range(1, i + 1):

        # Print the current number on the same line.
        print(j, end=" ")

    # Move to the next line after completing each row.
    print()

# Expected Output:
# 1 2 3 4 5
# 1 2 3 4
# 1 2 3
# 1 2
# 1
