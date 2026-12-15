
# Program 52: Number Triangle Pattern

rows = 5

# Outer loop controls the number of rows.
for i in range(1, rows + 1):

    # Inner loop prints numbers from 1 up to the current row number.
    for j in range(1, i + 1):

        # Print the current number on the same line.
        print(j, end=" ")

    # Move to the next line after completing each row.
    print()

# Expected Output:
# 1
# 1 2
# 1 2 3
# 1 2 3 4
# 1 2 3 4 5
