
# Program 64: Butterfly Pattern

rows = 5

# Upper half of the butterfly.
for i in range(1, rows + 1):

    # Formula: stars = current row number
    # Stars increase from 1 to 5.
    stars = i

    # Formula: spaces = 2 * (rows - i)
    # Middle spaces decrease from 8 to 0.
    spaces = 2 * (rows - i)

    # First inner loop prints stars on the left side.
    for j in range(1, stars + 1):
        print("* ", end="")

    # Print spaces between the two wings.
    # Each space is two characters wide for alignment.
    print("  " * spaces, end="")

    # Second inner loop prints stars on the right side.
    for j in range(1, stars + 1):
        print("* ", end="")

    # Move to the next line.
    print()


# Lower half of the butterfly.
# Start from rows - 1 to avoid repeating the middle row.
for i in range(rows - 1, 0, -1):

    # Stars decrease from 4 to 1.
    stars = i

    # Middle spaces increase from 2 to 8.
    spaces = 2 * (rows - i)

    # Print left-side stars.
    for j in range(1, stars + 1):
        print("* ", end="")

    # Print middle spaces.
    print("  " * spaces, end="")

    # Print right-side stars.
    for j in range(1, stars + 1):
        print("* ", end="")

    # Move to the next line.
    print()


# Expected Output:
# *                 *
# * *             * *
# * * *         * * *
# * * * *     * * * *
# * * * * * * * * * *
# * * * *     * * * *
# * * *         * * *
# * *             * *
# *                 *
