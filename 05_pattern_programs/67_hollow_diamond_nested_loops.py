
# Program 67: Hollow Diamond Star Pattern Using Nested Loops

rows = 5

# Outer loop prints the upper half of the diamond.
for i in range(1, rows + 1):

    # Formula: spaces = rows - i
    # Leading spaces decrease in every row.
    spaces = rows - i

    # Formula: total columns = 2 * i - 1
    # Each row has an odd number of positions.
    total_columns = 2 * i - 1

    # Print leading spaces.
    print(" " * spaces, end="")

    # Inner loop checks every column position.
    for j in range(1, total_columns + 1):

        # Print stars at the first and last positions.
        if j == 1 or j == total_columns:
            print("*", end="")
        else:
            # Print spaces between the boundary stars.
            print(" ", end="")

    # Move to the next line.
    print()


# Outer loop prints the lower half.
# Start from rows - 1 to avoid repeating the middle row.
for i in range(rows - 1, 0, -1):

    # Formula: spaces = rows - i
    spaces = rows - i

    # Formula: total columns = 2 * i - 1
    total_columns = 2 * i - 1

    # Print leading spaces.
    print(" " * spaces, end="")

    # Inner loop checks every column position.
    for j in range(1, total_columns + 1):

        # Print stars only at the boundaries.
        if j == 1 or j == total_columns:
            print("*", end="")
        else:
            print(" ", end="")

    # Move to the next line.
    print()


# Expected Output:
#     *
#    * *
#   *   *
#  *     *
# *       *
#  *     *
#   *   *
#    * *
#     *
