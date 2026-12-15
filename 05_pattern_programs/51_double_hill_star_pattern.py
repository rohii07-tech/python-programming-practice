
# Program 51: Double Hill Star Pattern

rows = 5

# Outer loop controls the number of rows.
for i in range(1, rows + 1):

    # Formula: spaces = rows - i
    # Spaces before the two hills decrease in every row.
    spaces = rows - i

    # Formula: stars = 2 * i - 1
    # Each hill gets an odd number of stars.
    stars = 2 * i - 1

    # Print spaces before the first hill.
    print(" " * spaces, end="")

    # Print the first hill.
    print("* " * stars, end="")

    # Print spaces between the two hills.
    print("  " * spaces, end="")

    # Print the second hill.
    print("* " * stars)

# Expected Output:
#     *                 *
#    * * *             * * *
#   * * * * *         * * * * *
#  * * * * * * *     * * * * * * *
# * * * * * * * * * * * * * * * * *
