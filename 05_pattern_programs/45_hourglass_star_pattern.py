
# Program 45: Hourglass Star Pattern

# Logic:
# Step 1: Initialize rows = 5.
#        This creates 5 rows in the upper half.

# Step 2: First outer loop prints the upper half.
#        Values of i = 1, 2, 3, 4, 5.

# Step 3: Calculate spaces and stars.
#        Spaces = i - 1
#        Stars = 2 * (rows - i) + 1

# Step 4: Upper half iterations:
#        i = 1 -> 0 spaces, 9 stars
#        i = 2 -> 1 space,  7 stars
#        i = 3 -> 2 spaces, 5 stars
#        i = 4 -> 3 spaces, 3 stars
#        i = 5 -> 4 spaces, 1 star

# Step 5: Second outer loop prints the lower half.
#        Values of i = 4, 3, 2, 1.
#        This avoids repeating the middle row.

# Step 6: Lower half:
#        i = 4 -> 3 spaces, 3 stars
#        i = 3 -> 2 spaces, 5 stars
#        i = 2 -> 1 space,  7 stars
#        i = 1 -> 0 spaces, 9 stars

# Formula:
# Spaces = i - 1
# Stars = 2 * (rows - i) + 1

# Expected Output:
# * * * * * * * * *
#  * * * * * * *
#   * * * * *
#    * * *
#     *
#    * * *
#   * * * * *
#  * * * * * * *
# * * * * * * * *

rows = 5

# Upper half of hourglass
for i in range(1, rows + 1):

    # Calculate leading spaces
    spaces = i - 1

    # Calculate decreasing stars
    stars = 2 * (rows - i) + 1

    # Print spaces and stars
    print(" " * spaces + "* " * stars)

# Lower half of hourglass
for i in range(rows - 1, 0, -1):

    # Calculate leading spaces
    spaces = i - 1

    # Calculate increasing stars
    stars = 2 * (rows - i) + 1

    # Print spaces and stars
    print(" " * spaces + "* " * stars)
