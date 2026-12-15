
# Program 53: Repeated Number Triangle Pattern

rows = 5

# Outer loop controls the number of rows.
for i in range(1, rows + 1):

    # Inner loop prints the current row number repeatedly.
    # Formula: repeat the current row number i times.
    for j in range(1, i + 1):

        # Print i instead of j because we want the same number in each row.
        print(i, end=" ")

    # Move to the next line after completing each row.
    print()

# Expected Output:
# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5
