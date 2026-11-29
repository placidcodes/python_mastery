# =============================================================================
# VARIABLES
# =============================================================================

# Variables are used to store data in Python.
# Think of a variable as a labeled box that holds a value you can reuse later.

name = "John Doe"
age = 25

print(name)  # John Doe
print(age)   # 25


# =============================================================================
# VARIABLE NAMING RULES
# =============================================================================

# 1. Must start with a letter or underscore
user_name = "Chris"
_user = "Admin"

# 2. Cannot start with a number
# 2name = "Chris"  # Invalid - causes a SyntaxError

# 3. Can only contain letters, numbers, and underscores
user_age = 20  # Valid

# 4. Variable names are case-sensitive
age = 20
Age = 30
AGE = 40

print(age)   # 20
print(Age)   # 30
print(AGE)   # 40


# =============================================================================
# NAMING CONVENTIONS
# =============================================================================

# Use snake_case (words separated by underscores — the Python standard)
first_name = "Chris"

# Use descriptive names (avoid vague names like x, temp, or data)
user_age = 20

print(first_name)  # Chris
print(user_age)    # 20


# =============================================================================
# VARIABLE REASSIGNMENT
# =============================================================================

# Variables can be updated after they are created.
# The new value simply replaces the old one.

score = 10
print(score)  # 10

score = 15
print(score)  # 15


# =============================================================================
# MULTIPLE ASSIGNMENT
# =============================================================================

# Assign the same value to multiple variables at once
x = y = z = 0
print(x, y, z)  # 0 0 0

# Assign different values to multiple variables in one line
a, b, c = 1, 2, 3
print(a, b, c)  # 1 2 3

# Swap two variables without a temporary variable
a, b = 10, 20
a, b = b, a
print(a, b)  # 20 10


# =============================================================================
# COMMENTS
# =============================================================================

# This is a single-line comment

# This is a
# multi-line
# comment

# You can also comment out code to disable it temporarily
# print("This line won't run")


# =============================================================================
# THE print() FUNCTION
# =============================================================================

print("Python")

# Printing variables
name = "Chris"
print(name)  # Chris

# Printing multiple values (separated by a space by default)
name = "Chris"
age = 20

print(name, age)  # Chris 20

# Printing numbers and calculations
print(5)        # 5
print(2 + 3)    # 5

# Changing the separator between multiple values
print(name, age, sep=" | ")  # Chris | 20


# =============================================================================
# f-STRINGS (Formatted String Literals)
# =============================================================================

# f-strings allow you to embed variables directly inside a string.
# Introduced in Python 3.6 — the most common and readable way to format strings.

name = "Chris"
age = 20

print(f"Hello, {name}!")               # Hello, Chris!
print(f"{name} is {age} years old.")   # Chris is 20 years old.

# You can also do calculations inside f-strings
print(f"In 5 years, {name} will be {age + 5}.")  # In 5 years, Chris will be 25.


# =============================================================================
# NEW LINES
# =============================================================================

# Each print() call starts on a new line by default.
print("One")
print("Two")

# Use \n inside a string to insert a newline manually
print("Line 1\nLine 2\nLine 3")


# =============================================================================
# THE end PARAMETER
# =============================================================================

# end controls what is printed after each print() call.
# Default is a newline character: end="\n"

# Replacing the newline with a space
print("Hello", end=" ")
print("World")  # Hello World

print()  # Prints a blank line

# Custom separators between print() calls
print("Apples", end=", ")
print("Bananas", end=", ")
print("Oranges")  # Apples, Bananas, Oranges
