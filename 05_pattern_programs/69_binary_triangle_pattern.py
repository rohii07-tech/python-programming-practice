
# Program 69: Binary Triangle Pattern

rows = 5

# Outer loop controls the number of rows.
for i in range(1, rows + 1):

    # Inner loop prints binary digits in each row.
    for j in range(1, i + 1):

        # If the sum of row and column is even, print 1.
        # Otherwise, print 0.
        if (i + j) % 2 == 0:
            print("1", end="")
        else:
            print("0", end="")

    # Move to the next line after each row.
    print()

# Expected Output:
# 1
# 01
# 101
# 0101
# 10101
