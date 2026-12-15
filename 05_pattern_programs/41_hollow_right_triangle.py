
# Program 41: Hollow Right Triangle Star Pattern

# Logic:
# Step 1: Initialize rows = 5.
#        We want to print 5 rows.

# Step 2: Outer loop controls the rows.
#        range(1, rows + 1) generates 1, 2, 3, 4, 5.

# Step 3: Inner loop controls the columns.
#        In every row, columns run from 1 to the current row number.

# Step 4: Check the conditions:
#        If column == 1:
#            Print a star in the first column.
#
#        If column == i:
#            Print a star in the last column.
#
#        If i == rows:
#            Print stars throughout the last row.
#
#        Otherwise:
#            Print spaces.

# Formula / Conditions:
# First column = j == 1
# Last column = j == i
# Last row = i == rows

# Expected Output:
# *
# * *
# *   *
# *     *
# * * * * *

rows = 5

# Outer loop controls rows
for i in range(1, rows + 1):

    # Inner loop controls columns
    for j in range(1, i + 1):

        # Check boundary conditions
        if j == 1 or j == i or i == rows:
            print("*", end=" ")
        else:
            print(" ", end=" ")

    # Move to the next row
    print()
