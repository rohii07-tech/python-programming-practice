
# Program 38: Inverted Pyramid Star Pattern

# Logic:
# Step 1: Initialize rows = 5.
#        We want to print 5 rows.

# Step 2: Outer loop controls the rows.
#        range(1, rows + 1) generates 1, 2, 3, 4, 5.

# Step 3: In every iteration:
#        Spaces increase by 1.
#        Stars decrease by 1.

# Step 4: Iteration 1 (i = 1):
#        Spaces = 0
#        Stars = 5

# Step 5: Iteration 2 (i = 2):
#        Spaces = 1
#        Stars = 4

# Step 6: Iteration 3 (i = 3):
#        Spaces = 2
#        Stars = 3

# Step 7: Iteration 4 (i = 4):
#        Spaces = 3
#        Stars = 2

# Step 8: Iteration 5 (i = 5):
#        Spaces = 4
#        Stars = 1

# Formula:
# Number of spaces = i - 1
# Number of stars = rows - i + 1

# Expected Output:
# * * * * *
#  * * * *
#   * * *
#    * *
#     *

rows = 5

# Outer loop controls the rows
for i in range(1, rows + 1):

    # Calculate spaces before stars
    spaces = i - 1

    # Calculate stars for current row
    stars = rows - i + 1

    # Print spaces and stars
    print(" " * spaces + "* " * stars)
