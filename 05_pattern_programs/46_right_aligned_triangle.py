
# Program 46: Right-Aligned Triangle Star Pattern

rows = 5

# Outer loop controls the number of rows.
for i in range(1, rows + 1):

    # Formula: spaces = total rows - current row number
    # Spaces decrease by 1 in each new row.
    spaces = rows - i

    # Formula: stars = current row number
    # Stars increase by 1 in each new row.
    stars = i

    # Print spaces first, then stars.
    print("  " * spaces + "* " * stars)

# Expected Output:
#         *
#       * *
#     * * *
#   * * * *
# * * * * *
