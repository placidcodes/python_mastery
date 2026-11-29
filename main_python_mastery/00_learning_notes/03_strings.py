# =============================================================================
# PYTHON STRINGS — Complete Beginner's Notes
# Source: FreeCodeCamp + extras
# =============================================================================


# -----------------------------------------------------------------------------
# 1. WHAT IS A STRING?
# -----------------------------------------------------------------------------
# A string is a sequence of characters wrapped in single or double quotes.

my_str_1 = "Hello"
my_str_2 = 'World'

# Multi-line strings use triple quotes (single or double):
my_str_3 = """Multiline
string"""
my_str_4 = '''Another
multiline
string'''

# Mixing quote types to avoid conflicts:
msg   = "It's a sunny day"         # single quote inside → wrap with double
quote = 'She said, "Hello World!"' # double quote inside → wrap with single

# Escaping quotes with a backslash:
msg   = 'It\'s a sunny day'
quote = "She said, \"Hello World!\""


# -----------------------------------------------------------------------------
# 2. BASIC STRING INFO
# -----------------------------------------------------------------------------

my_str = "Hello world"

# Length
print(len(my_str))          # 11

# Check if a substring exists ('in' operator → returns True/False)
print("Hello" in my_str)    # True
print("hey"   in my_str)    # False
print("e"     in my_str)    # True


# -----------------------------------------------------------------------------
# 3. INDEXING
# -----------------------------------------------------------------------------
# Each character has a numbered position (index), starting at 0.
#
#   H  e  l  l  o     w  o  r  l  d
#   0  1  2  3  4  5  6  7  8  9  10
#  -11-10 -9 -8 -7 -6 -5 -4 -3 -2 -1   ← negative indices

my_str = "Hello world"
print(my_str[0])    # H  (first character)
print(my_str[6])    # w
print(my_str[-1])   # d  (last character)
print(my_str[-4])   # o


# -----------------------------------------------------------------------------
# 4. STRINGS ARE IMMUTABLE
# -----------------------------------------------------------------------------
# You CANNOT change individual characters of an existing string.
# You CAN point the variable at a brand-new string (reassignment).

greeting = "hi"
greeting = "hello"   # ✅ reassignment is fine
print(greeting)      # hello

# greeting[0] = "H"  # ❌ TypeError — strings can't be modified in place

# Other immutable types: int, float, bool, tuple, range


# -----------------------------------------------------------------------------
# 5. STRING CONCATENATION
# -----------------------------------------------------------------------------
# Join strings with the + operator:

my_str_1 = "Hello"
my_str_2 = "World"
result    = my_str_1 + " " + my_str_2
print(result)        # Hello World

# You can't concatenate a string directly with a number — convert first:
name = "Arvin Blase"
age  = 26
print(name + " " + str(age))   # Arvin Blase 26

# Augmented assignment (+=):
name_and_age  = "John Doe"
name_and_age += " " + str(27)
print(name_and_age)            # John Doe 27

# Repeat a string with the * operator:
print("ha" * 3)   # hahaha


# -----------------------------------------------------------------------------
# 6. F-STRINGS (String Interpolation) — RECOMMENDED
# -----------------------------------------------------------------------------
# Prefix the string with f (or F) and embed variables/expressions in {}.

name = "John Doe"
age  = 27
print(f"My name is {name} and I am {age} years old.")

num1, num2 = 5, 10
print(f"The sum of {num1} and {num2} is {num1 + num2}.")

# You can format numbers inside f-strings:
price = 9.5
print(f"Price: ${price:.2f}")   # Price: $9.50  (2 decimal places)


# -----------------------------------------------------------------------------
# 7. STRING SLICING
# -----------------------------------------------------------------------------
# Extract a portion of a string.
#
# Syntax:  string[start : stop : step]
#   start → index to begin (inclusive, default 0)
#   stop  → index to end   (exclusive, default end of string)
#   step  → how many characters to skip (default 1)

my_str = "Hello world"
print(my_str[1:4])     # ell   (index 1, 2, 3 — stop is excluded)
print(my_str[:7])      # Hello w  (from start up to index 6)
print(my_str[6:])      # world (from index 6 to end)
print(my_str[:])       # Hello world (whole string)

# Step parameter:
print(my_str[0:11:2])  # Hlwrd  (every 2nd character)

# Reverse a string:
print(my_str[::-1])    # dlrow olleH

# Slicing never modifies the original:
print(my_str)          # Hello world  (unchanged)


# -----------------------------------------------------------------------------
# 8. COMMON STRING METHODS
# -----------------------------------------------------------------------------
# Methods are built-in functions called on a string with dot notation.
# They return a NEW string — the original is unchanged.

s = "hello world"

# Case conversion
print(s.upper())        # HELLO WORLD
print(s.lower())        # hello world
print(s.capitalize())   # Hello world  (first letter only)
print(s.title())        # Hello World  (first letter of every word)
print(s.swapcase())     # HELLO WORLD → hello world (swaps upper↔lower)

# Whitespace
padded = "  hello world  "
print(padded.strip())   # "hello world"   (both sides)
print(padded.lstrip())  # "hello world  " (left side only)
print(padded.rstrip())  # "  hello world" (right side only)

# Search & replace
print(s.replace("hello", "hi"))     # hi world
print(s.find("world"))              # 6  (index of first match, -1 if not found)
print(s.index("world"))             # 6  (like find, but raises ValueError if not found)
print(s.count("o"))                 # 2

# Split & join
words = s.split()                   # ['hello', 'world']  (splits on whitespace)
print(words)
csv_line = "a,b,c"
print(csv_line.split(","))          # ['a', 'b', 'c']

my_list = ["hello", "world"]
print(" ".join(my_list))            # hello world
print("-".join(my_list))            # hello-world

# Boolean checks (return True or False)
print(s.startswith("hello"))        # True
print(s.endswith("world"))          # True
print(s.isupper())                  # False
print(s.islower())                  # True
print("12345".isdigit())            # True  (all characters are digits)
print("hello".isalpha())            # True  (all characters are letters)
print("hello123".isalnum())         # True  (letters and/or digits, no spaces)
print("   ".isspace())              # True  (only whitespace)

# Padding / alignment
print("hi".center(10))             # "    hi    "
print("hi".ljust(10, "-"))         # "hi--------"
print("hi".rjust(10, "-"))         # "--------hi"
print("42".zfill(5))               # "00042"  (pad with leading zeros)


# -----------------------------------------------------------------------------
# 9. ESCAPE CHARACTERS
# -----------------------------------------------------------------------------
# Special sequences starting with a backslash (\):

print("Line 1\nLine 2")   # \n  → new line
print("col1\tcol2")       # \t  → tab
print("back\\slash")      # \\  → literal backslash
print("say \"hi\"")       # \"  → literal double quote
print('it\'s fine')       # \'  → literal single quote

# Raw strings (r"...") treat backslashes as literal — useful for file paths:
path = r"C:\Users\Name\Documents"
print(path)               # C:\Users\Name\Documents


# -----------------------------------------------------------------------------
# 10. STRING FORMATTING WITH format()  (older style, still common)
# -----------------------------------------------------------------------------

print("My name is {} and I am {} years old.".format("Alice", 30))
print("Pi is approximately {:.4f}".format(3.14159265))


# -----------------------------------------------------------------------------
# 11. CONVERTING OTHER TYPES TO / FROM STRINGS
# -----------------------------------------------------------------------------

# Any type → string
print(str(42))       # "42"
print(str(3.14))     # "3.14"
print(str(True))     # "True"

# String → number (only works if the string contains a valid number)
print(int("42"))     # 42
print(float("3.14")) # 3.14


# -----------------------------------------------------------------------------
# 12. ITERATING OVER A STRING
# -----------------------------------------------------------------------------
# Strings are iterable — you can loop over every character:

for char in "Hello":
    print(char)     # H  e  l  l  o  (one per line)

# Use enumerate() to get both the index and the character:
for index, char in enumerate("Hello"):
    print(index, char)


# -----------------------------------------------------------------------------
# 13. USEFUL BUILT-IN FUNCTIONS WITH STRINGS
# -----------------------------------------------------------------------------

print(len("Hello"))            # 5
print(min("hello"))            # 'e'  (smallest character by ASCII value)
print(max("hello"))            # 'o'  (largest character by ASCII value)
print(sorted("hello"))         # ['e', 'h', 'l', 'l', 'o']
print(list("hello"))           # ['h', 'e', 'l', 'l', 'o']
print(ord("A"))                # 65   (ASCII/Unicode code point)
print(chr(65))                 # 'A'  (character from code point)
