
# Program 44: Butterfly Star Pattern

# Logic:
# Step 1: Initialize rows = 4.
#        This creates 4 rows in the upper half.

# Step 2: Outer loop prints the upper half.
#        Values of i = 1, 2, 3, 4.

# Step 3: First inner loop prints stars on the left.
#        Number of left stars = i

# Step 4: Calculate middle spaces.
#        Spaces = 2 * (rows - i)

# Step 5: Second inner loop prints stars on the right.
#        Number of right stars = i

# Step 6: Second outer loop prints the lower half.
#        Values of i = 3, 2, 1.
#        We skip 4 to avoid repeating the middle row.

# Formula:
# Left stars = i
# Middle spaces = 2 * (rows - i)
# Right stars = i

# Expected Output:
# *        *
# * *    * *
# * * *  * * *
# * * * * * * * *
# * * *  * * *
# * *    * *
# *        *

rows = 4

# Upper half of butterfly
for i in range(1, rows + 1):

    # Print left-side stars
    for j in range(1, i + 1):
        print("* ", end="")

    # Calculate and print middle spaces
    spaces = 2 * (rows - i)
    print("  " * spaces, end="")

    # Print right-side stars
    for j in range(1, i + 1):
        print("* ", end="")

    # Move to next row
    print()

# Lower half of butterfly
for i in range(rows - 1, 0, -1):

    # Print left-side stars
    for j in range(1, i + 1):
        print("* ", end="")

    # Calculate and print middle spaces
    spaces = 2 * (rows - i)
    print("  " * spaces, end="")

    # Print right-side stars
    for j in range(1, i + 1):
        print("* ", end="")

    # Move to next row
    print()
