
# Program 70: Concentric Square Number Pattern

n = 4

# Total rows and columns are calculated using 2*n - 1.
# Formula: 2 * 4 - 1 = 7 rows and 7 columns.
size = 2 * n - 1

# Outer loop controls the rows.
for i in range(size):

    # Inner loop controls the columns.
    for j in range(size):

        # Calculate the distance from all four boundaries.
        top = i
        left = j
        bottom = size - 1 - i
        right = size - 1 - j

        # Find the minimum distance from the boundaries.
        # Add 1 to get the number to print.
        value = n - min(top, left, bottom, right)

        print(value, end=" ")

    # Move to the next row.
    print()

# Expected Output:
# 4 4 4 4 4 4 4
# 4 3 3 3 3 3 4
# 4 3 2 2 2 3 4
# 4 3 2 1 2 3 4
# 4 3 2 2 2 3 4
# 4 3 3 3 3 3 4
# 4 4 4 4 4 4 4
