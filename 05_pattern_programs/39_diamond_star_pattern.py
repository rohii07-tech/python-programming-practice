
# Program 39: Diamond Star Pattern

# Logic:
# Step 1: Initialize rows = 5.
#        This represents the upper half of the diamond.

# Step 2: First outer loop prints the upper pyramid.
#        Values of i = 1, 2, 3, 4, 5.

# Step 3: Calculate spaces and stars:
#        Spaces = rows - i
#        Stars = 2 * i - 1

# Step 4: Upper half iterations:
#        i = 1 -> 4 spaces, 1 star
#        i = 2 -> 3 spaces, 3 stars
#        i = 3 -> 2 spaces, 5 stars
#        i = 4 -> 1 space,  7 stars
#        i = 5 -> 0 spaces, 9 stars

# Step 5: Second outer loop prints the lower half.
#        Values of i = 4, 3, 2, 1.
#        We start from rows - 1 to avoid repeating
#        the middle row.

# Step 6: Lower half iterations:
#        i = 4 -> 1 space, 7 stars
#        i = 3 -> 2 spaces, 5 stars
#        i = 2 -> 3 spaces, 3 stars
#        i = 1 -> 4 spaces, 1 star

# Formulas:
# Upper and lower spaces = rows - i
# Number of stars = (2 * i) - 1

# Expected Output:
#     *
#    * * *
#   * * * * *
#  * * * * * * *
# * * * * * * * * *
#  * * * * * * *
#   * * * * *
#    * * *
#     *

rows = 5

# Upper half of diamond
for i in range(1, rows + 1):

    # Calculate spaces
    spaces = rows - i

    # Calculate odd number of stars
    stars = (2 * i) - 1

    # Print spaces and stars
    print(" " * spaces + "* " * stars)

# Lower half of diamond
for i in range(rows - 1, 0, -1):

    # Calculate spaces
    spaces = rows - i

    # Calculate odd number of stars
    stars = (2 * i) - 1

    # Print spaces and stars
    print(" " * spaces + "* " * stars)
