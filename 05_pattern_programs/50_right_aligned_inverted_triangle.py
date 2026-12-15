
# Program 50: Right-Aligned Inverted Triangle Star Pattern

rows = 5

# Outer loop controls the number of rows.
for i in range(1, rows + 1):

    # Formula: spaces = current row number - 1
    # Spaces increase by 1 in every row.
    spaces = i - 1

    # Formula: stars = total rows - current row number + 1
    # Stars decrease by 1 in every row.
    stars = rows - i + 1

    # Print spaces first, followed by stars.
    print("  " * spaces + "* " * stars)

# Expected Output:
# * * * * *
#   * * * *
#     * * *
#       * *
#         *
