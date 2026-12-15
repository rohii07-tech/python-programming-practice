
# Program 57: Number Diamond Pattern

rows = 5

# Upper half of the diamond.
for i in range(1, rows + 1):

    # Formula: spaces = rows - i
    # Spaces decrease as the pyramid expands.
    spaces = rows - i

    # Print leading spaces.
    print(" " * spaces, end="")

    # First inner loop prints numbers in increasing order.
    # Example: for row 4, it prints 1234.
    for j in range(1, i + 1):
        print(j, end="")

    # Second inner loop prints numbers in decreasing order.
    # Start from i - 1 to avoid repeating the middle number.
    # Example: for row 4, it prints 321.
    for j in range(i - 1, 0, -1):
        print(j, end="")

    # Move to the next line.
    print()


# Lower half of the diamond.
# Start from rows - 1 to avoid repeating the middle row.
for i in range(rows - 1, 0, -1):

    # Formula: spaces = rows - i
    # Spaces increase as the diamond becomes narrower.
    spaces = rows - i

    # Print leading spaces.
    print(" " * spaces, end="")

    # Print numbers in increasing order.
    for j in range(1, i + 1):
        print(j, end="")

    # Print numbers in decreasing order.
    for j in range(i - 1, 0, -1):
        print(j, end="")

    # Move to the next line.
    print()


# Expected Output:
#     1
#    121
#   12321
#  1234321
# 123454321
#  1234321
#   12321
#    121
#     1
