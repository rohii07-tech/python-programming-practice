
# Program 43: Hollow Inverted Pyramid Star Pattern

# Logic:
# Step 1: Initialize rows = 5.
#        We want to print 5 rows.

# Step 2: Outer loop controls rows.
#        range(1, rows + 1) generates 1, 2, 3, 4, 5.

# Step 3: Leading spaces increase in every row.
#        Spaces = i - 1

# Step 4: Inner loop controls columns.
#        Total columns = (2 * (rows - i)) + 1

# Step 5: Check the conditions:
#        If j == 1:
#            Print the left boundary star.
#
#        If j == total_columns:
#            Print the right boundary star.
#
#        If i == 1:
#            Print all stars in the first row.
#
#        Otherwise:
#            Print spaces.

# Formula:
# Leading spaces = i - 1
# Total columns = (2 * (rows - i)) + 1
# Left boundary = j == 1
# Right boundary = j == total_columns

# Expected Output:
# *********
#  *     *
#   *   *
#    * *
#     *

rows = 5

# Outer loop controls rows
for i in range(1, rows + 1):

    # Calculate leading spaces
    spaces = i - 1

    # Calculate total columns
    total_columns = (2 * (rows - i)) + 1

    # Print leading spaces
    print(" " * spaces, end="")

    # Inner loop controls columns
    for j in range(1, total_columns + 1):

        # Check boundary conditions
        if j == 1 or j == total_columns or i == 1:
            print("*", end="")
        else:
            print(" ", end="")

    # Move to the next row
    print()
