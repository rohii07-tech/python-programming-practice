
# Program 65: X Star Pattern

rows = 5

# Outer loop controls the rows.
for i in range(rows):

    # Inner loop controls the columns.
    for j in range(rows):

        # Print a star when the position belongs to either diagonal.
        # Condition 1: i == j represents the top-left to bottom-right diagonal.
        # Condition 2: i + j == rows - 1 represents the top-right to bottom-left diagonal.
        if i == j or i + j == rows - 1:
            print("*", end=" ")
        else:
            # Print spaces at all other positions.
            print(" ", end=" ")

    # Move to the next line after completing each row.
    print()

# Expected Output:
# *       *
#   *   *
#     *
#   *   *
# *       *
