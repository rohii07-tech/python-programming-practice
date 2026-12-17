
# Program 276: Advanced map() Function in Python

# Example 1: Convert numbers into squares.

numbers = [1, 2, 3, 4, 5]

# lambda calculates the square of each number.
squares = map(lambda number: number * number, numbers)

# Convert the map iterator into a list.
print("Squares:", list(squares))


# Example 2: Convert names into uppercase.

names = ["rohini", "priya", "sneha"]

# str.upper converts each name into uppercase.
uppercase_names = map(str.upper, names)

print("Uppercase Names:", list(uppercase_names))


# Example 3: Add two lists element by element.

list1 = [10, 20, 30, 40]
list2 = [1, 2, 3, 4]

# map() applies the addition function to corresponding elements.
result = map(lambda a, b: a + b, list1, list2)

print("Addition Results:", list(result))


# Example 4: Convert string numbers into integers.

string_numbers = ["10", "20", "30", "40"]

# int converts every string into an integer.
integer_numbers = map(int, string_numbers)

print("Integer Numbers:", list(integer_numbers))


# Example 5: Calculate prices after adding 18% tax.

prices = [100, 200, 300, 400]

# Add 18% tax to every price.
final_prices = map(lambda price: price + (price * 18 / 100), prices)

print("Prices with Tax:", list(final_prices))


# Expected Output:
# Squares: [1, 4, 9, 16, 25]
# Uppercase Names: ['ROHINI', 'PRIYA', 'SNEHA']
# Addition Results: [11, 22, 33, 44]
# Integer Numbers: [10, 20, 30, 40]
# Prices with Tax: [118.0, 236.0, 354.0, 472.0]
