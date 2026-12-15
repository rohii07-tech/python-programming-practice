
# Program 42: Hollow Pyramid Star Pattern

# Logic:
# Step 1: Initialize rows = 5.
#        We want to print 5 rows.

# Step 2: Outer loop controls the rows.
#        range(1, rows + 1) generates 1, 2, 3, 4, 5.

# Step 3: First inner loop prints spaces before stars.
#        Spaces = rows - i

# Step 4: Second inner loop controls the pyramid width.
#        Total columns = (2 * i) - 1

# Step 5: Check the conditions:
#        If j == 1:
#            Print the first boundary star.
#
#        If j == (2 * i) - 1:
#            Print the last boundary star.
#
#        If i == rows:
#            Print all stars in the last row.
#
#        Otherwise:
#            Print spaces.

# Formula:
# Leading spaces = rows - i
# Total columns = (2 * i) - 1
# First boundary = j == 1
# Last boundary = j == (2 * i) - 1

# Expected Output:
#     *
#    * *
#   *   *
#  *     *
# *********

rows = 5

# Outer loop controls rows
for i in range(1, rows + 1):

    # Print leading spaces
    print(" " * (rows - i), end="")

    # Inner loop controls columns
    for j in range(1, (2 * i)):

        # Check boundary conditions
        if j == 1 or j == (2 * i) - 1 or i == rows:
            print("*", end="")
        else:
            print(" ", end="")

    # Move to the next row
    print()
