
# Program 48: Sandglass Star Pattern

rows = 5

# Upper half: stars decrease from 9 to 1.
for i in range(1, rows + 1):

    # Formula: spaces = current row number - 1
    # Spaces increase in every row.
    spaces = i - 1

    # Formula: stars = 2 * (rows - i) + 1
    # Stars decrease by 2 in every row.
    stars = 2 * (rows - i) + 1

    # Print spaces first, followed by stars.
    print(" " * spaces + "* " * stars)

# Lower half: stars increase from 3 to 9.
for i in range(rows - 1, 0, -1):

    # Formula: spaces = current row number - 1
    # Spaces decrease in every row.
    spaces = i - 1

    # Formula: stars = 2 * (rows - i) + 1
    # Stars increase by 2 in every row.
    stars = 2 * (rows - i) + 1

    # Print spaces first, followed by stars.
    print(" " * spaces + "* " * stars)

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
