
# Program 56: Palindromic Number Pyramid

rows = 5

# Outer loop controls the number of rows.
for i in range(1, rows + 1):

    # Formula: spaces = rows - i
    # Leading spaces decrease in every row.
    spaces = rows - i

    # Print leading spaces to center the pyramid.
    print(" " * spaces, end="")

    # First inner loop prints numbers in increasing order.
    # Example: for row 4, it prints 1 2 3 4.
    for j in range(1, i + 1):
        print(j, end="")

    # Second inner loop prints numbers in decreasing order.
    # Start from i - 1 to avoid repeating the middle number.
    # Example: for row 4, it prints 3 2 1.
    for j in range(i - 1, 0, -1):
        print(j, end="")

    # Move to the next line after completing each row.
    print()

# Expected Output:
#     1
#    121
#   12321
#  1234321
# 123454321
