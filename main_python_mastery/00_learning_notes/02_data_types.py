# =============================================================================
# DATA TYPES
# =============================================================================

# A data type describes the kind of value a variable holds.
# Python automatically infers the data type — you don't need to declare it.


# =============================================================================
# COMMON DATA TYPES
# =============================================================================

# --- Integer ---
# A whole number (no decimal point). Can be positive, negative, or zero.
my_integer = 10
print("Integer:", my_integer)   # Integer: 10

# --- Float ---
# A number with a decimal point.
my_float = 4.50
print("Float:", my_float)       # Float: 4.5

# --- String ---
# A sequence of characters enclosed in single or double quotes.
my_string = "hello"
print("String:", my_string)     # String: hello

# --- Boolean ---
# Represents one of two values: True or False.
# Booleans are the result of comparisons and conditions.
my_boolean = True
print("Boolean:", my_boolean)   # Boolean: True

# --- List ---
# An ordered, mutable collection. Can hold mixed data types.
# "Mutable" means you can change, add, or remove items after creation.
my_list = [22, "Hello world", 3.14, True]
print("List:", my_list)         # List: [22, 'Hello world', 3.14, True]

# --- Tuple ---
# An ordered, immutable collection enclosed in parentheses.
# "Immutable" means it cannot be changed after creation.
my_tuple = (7, "hello", 8.5)
print("Tuple:", my_tuple)       # Tuple: (7, 'hello', 8.5)

# --- Set ---
# An unordered collection of unique elements.
# Duplicate values are automatically removed.
my_set = {7, "hello", 8.5, 7}  # The duplicate 7 will be removed
print("Set:", my_set)           # Set: {8.5, 7, 'hello'} (order may vary)

# --- Dictionary ---
# A collection of key-value pairs enclosed in curly braces.
# Keys must be unique; values can be any data type.
my_dict = {"name": "Alice", "age": 22}
print("Dictionary:", my_dict)   # Dictionary: {'name': 'Alice', 'age': 22}

# --- Range ---
# Represents a sequence of numbers. Commonly used in loops.
my_range = range(5)
print("Range:", my_range)       # Range: range(0, 5)
print("Range as list:", list(my_range))  # Range as list: [0, 1, 2, 3, 4]

# --- None ---
# Represents the absence of a value. Often used as a default or placeholder.
my_none = None
print("None:", my_none)         # None: None


# =============================================================================
# THE type() FUNCTION
# =============================================================================

# type() returns the data type (class) of a variable.

developer = "Devin"
score = 42
temperature = 36.6
is_active = True

print(type(developer))    # <class 'str'>
print(type(score))        # <class 'int'>
print(type(temperature))  # <class 'float'>
print(type(is_active))    # <class 'bool'>


# =============================================================================
# THE isinstance() FUNCTION
# =============================================================================

# isinstance() checks whether a variable belongs to a specific data type (or types).
# Syntax: isinstance(object, classinfo)
# Returns True if the object matches, otherwise False.

# Example 1: basic check
account_balance = 12
print(isinstance(account_balance, int))    # True

# Example 2: the string "12" is NOT an int
account_balance_str = "12"
print(isinstance(account_balance_str, int))  # False

# Example 3: checking against multiple types at once
temperature = 36.6
print(isinstance(temperature, (int, float)))  # True — matches float


# =============================================================================
# type() vs isinstance()
# =============================================================================

# type() checks for an exact match only.
# isinstance() also returns True for subclasses (supports inheritance).
# In real-world Python, isinstance() is almost always preferred.

# Example: type() misses subclasses; isinstance() catches them
print(type(True) == int)         # False (type() is strict)
print(isinstance(True, int))     # True (bool is a subclass of int in Python)


# =============================================================================
# TYPE CONVERSION (CASTING)
# =============================================================================

# You can convert between types using built-in functions.

# int() — converts to integer (truncates decimals, doesn't round)
print(int(3.9))       # 3
print(int("42"))      # 42

# float() — converts to float
print(float(5))       # 5.0
print(float("3.14"))  # 3.14

# str() — converts to string
print(str(100))       # "100"
print(str(3.14))      # "3.14"

# bool() — converts to boolean
# Falsy values: 0, 0.0, "", None, [], {}, ()
# Everything else is truthy
print(bool(0))        # False
print(bool(1))        # True
print(bool(""))       # False
print(bool("hello"))  # True
