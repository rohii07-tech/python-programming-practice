
# Program 37: Pyramid Star Pattern

# Logic:
# Step 1: Initialize rows = 5.
#        We want to print 5 rows.

# Step 2: Outer loop controls the rows.
#        range(1, rows + 1) generates 1, 2, 3, 4, 5.

# Step 3: Each row needs spaces before printing stars.
#
# Step 4: First iteration: i = 1
#        Spaces = 4, Stars = 1
#
# Step 5: Second iteration: i = 2
#        Spaces = 3, Stars = 2
#
# Step 6: Third iteration: i = 3
#        Spaces = 2, Stars = 3
#
# Step 7: Fourth iteration: i = 4
#        Spaces = 1, Stars = 4
#
# Step 8: Fifth iteration: i = 5
#        Spaces = 0, Stars = 5

# Formula:
# Number of spaces = rows - i
# Number of stars = i

rows = 5

# Outer loop controls rows
for i in range(1, rows + 1):

    # Calculate spaces before stars
    spaces = rows - i

    # Print spaces and stars
    print(" " * spaces + "* " * i)


# Program 37: Pyramid Star Pattern

# Logic:
# Total rows = 5
# Number of spaces = rows - i
# Number of stars = i

# Loop iteration:
# i = 1 -> 4 spaces + 1 star
# i = 2 -> 3 spaces + 2 stars
# i = 3 -> 2 spaces + 3 stars
# i = 4 -> 1 space  + 4 stars
# i = 5 -> 0 spaces + 5 stars

# Expected Output:
#     *
#    * *
#   * * *
#  * * * *
# * * * * *

rows = 5

for i in range(1, rows + 1):
    spaces = rows - i
    print(" " * spaces + "* " * i)
