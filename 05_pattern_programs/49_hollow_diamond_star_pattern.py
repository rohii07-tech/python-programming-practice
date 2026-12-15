
# Program 49: Hollow Diamond Star Pattern

rows = 5

# Upper half of the diamond.
for i in range(1, rows + 1):

    # Formula: spaces = rows - i
    # Spaces decrease in every row.
    spaces = rows - i

    # Formula: total columns = 2 * i - 1
    # This gives an odd number of positions in each row.
    total_columns = 2 * i - 1

    # Print leading spaces.
    print(" " * spaces, end="")

    # Inner loop checks every position in the current row.
    for j in range(1, total_columns + 1):

        # Print stars at the first and last positions.
        if j == 1 or j == total_columns:
            print("*", end="")
        else:
            # Print spaces between the boundary stars.
            print(" ", end="")

    # Move to the next line after each row.
    print()


# Lower half of the diamond.
# Start from rows - 1 to avoid repeating the middle row.
for i in range(rows - 1, 0, -1):

    # Formula: spaces = rows - i
    # Spaces increase as the diamond becomes narrower.
    spaces = rows - i

    # Formula: total columns = 2 * i - 1
    total_columns = 2 * i - 1

    # Print leading spaces.
    print(" " * spaces, end="")

    # Check every position in the current row.
    for j in range(1, total_columns + 1):

        # Print stars only at the boundary positions.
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
