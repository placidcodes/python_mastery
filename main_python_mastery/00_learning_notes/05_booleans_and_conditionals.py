"""
=====================================================
 BOOLEANS AND CONDITIONALS
=====================================================

This file is meant to be run top to bottom with:
    python 05_booleans_and_conditionals.py

Every concept below has a short explanation followed by
runnable code, so you can see the output for yourself.
"""

print("=" * 55)
print("1. COMPARISON OPERATORS")
print("=" * 55)

# Comparison operators compare two values and always return
# a boolean: True or False.
#
#   ==   Equal                  Checks if two values are equal
#   !=   Not equal              Checks if two values are not equal
#   >    Greater than           Left side bigger than right side
#   <    Less than              Left side smaller than right side
#   >=   Greater than or equal
#   <=   Less than or equal

print(5 == 5)   # True
print(5 != 3)   # True
print(7 > 10)   # False
print(2 < 9)    # True
print(4 >= 4)   # True
print(3 <= 1)   # False


print("\n" + "=" * 55)
print("2. THE if STATEMENT")
print("=" * 55)

# Basic syntax:
#   if condition:
#       # code block (must be indented, 4 spaces by convention)
#
# - "condition" is any expression that evaluates to True or False.
# - The colon (:) is required.
# - The indented block only runs if the condition is True.
# - "pass" is a placeholder that does nothing -- useful when a
#   block can't be left empty.

age = 18
if age >= 18:
    print("You are an adult")  # You are an adult

age = 12
if age >= 18:
    print("You are an adult")  # nothing happens, condition is False


print("\n" + "=" * 55)
print("3. if...else")
print("=" * 55)

# else runs only when the if condition is False.
# Syntax:
#   if condition:
#       pass
#   else:
#       pass

age = 12
if age >= 18:
    print("You are an adult")
else:
    print("You are not an adult yet")  # You are not an adult yet

# IMPORTANT: nothing else can sit between the if block and its
# matching else. The following would raise a SyntaxError:
#
#   if age >= 18:
#       print("You are an adult")
#   print("Almost there!")
#   else:                          # SyntaxError: invalid syntax
#       print("You are not an adult yet")


print("\n" + "=" * 55)
print("4. elif (else if)")
print("=" * 55)

# Use elif to check multiple conditions in sequence.
# Python checks them top to bottom and stops at the first True one.
# You can chain as many elif clauses as you need, and the final
# else is optional.

age = 12
if age >= 18:
    print("You are an adult")
elif age >= 13:
    print("You are a teenager")
else:
    print("You are a child")  # You are a child


print("\n" + "=" * 55)
print("5. NESTED if STATEMENTS")
print("=" * 55)

# You can put an if statement inside another if statement.
# Be careful: an else attaches to the nearest unmatched if.

is_citizen = True
age = 25

if is_citizen:
    if age >= 18:
        print("You are eligible to vote")  # You are eligible to vote
    else:
        print("You are a citizen, but too young to vote")
else:
    print("You are not eligible to vote")


print("\n" + "=" * 55)
print("6. TRUTHY AND FALSY VALUES")
print("=" * 55)

# Every value in Python has a built-in sense of True-ness or
# False-ness when used in a logical context (like an if statement).
#
# Common FALSY values:
#   None
#   False
#   0          (int zero)
#   0.0        (float zero)
#   ""         (empty string)
#   []         (empty list)
#   {}         (empty dict)
#   ()         (empty tuple)
#   set()      (empty set)
#
# Everything else (non-zero numbers, non-empty strings/lists/etc.)
# is TRUTHY.
#
# Use the built-in bool() function to check directly:

print(bool(0))          # False
print(bool(42))         # True
print(bool(""))         # False
print(bool("hello"))    # True
print(bool([]))         # False  <- not in the original notes, but essential!
print(bool([1, 2]))     # True
print(bool(None))       # False


print("\n" + "=" * 55)
print("7. BOOLEAN OPERATORS: and / or / not")
print("=" * 55)

# --- and ---
# Returns the FIRST operand if it is falsy, otherwise returns the
# SECOND operand. Both sides must be truthy for the overall result
# to be truthy. It is a short-circuit operator: Python stops
# evaluating as soon as the outcome is certain.

is_citizen = True
age = 25
print(is_citizen and age)  # 25 (is_citizen is truthy, so 'and' returns age)

if is_citizen and age >= 18:
    print("You are eligible to vote")  # You are eligible to vote
else:
    print("You are not eligible to vote")

# --- or ---
# Returns the FIRST operand if it is truthy, otherwise returns the
# SECOND operand. Only one side needs to be truthy for the overall
# result to be truthy. Also short-circuits.

age = 19
is_employed = False
print(age or is_employed)  # 19 (age is truthy, so 'or' returns it immediately)

age = 19
is_student = True
if age < 18 or is_student:
    print("You are eligible for a student discount")  # eligible
else:
    print("You are not eligible for a student discount")

# --- not ---
# Takes a single operand and flips its boolean value.
# Converts truthy -> False, and falsy -> True.
# Always returns True or False (unlike 'and'/'or').

print(not "")       # True  (empty string is falsy)
print(not "Hello")  # False (non-empty string is truthy)
print(not 0)        # True  (0 is falsy)
print(not 1)        # False (1 is truthy)
print(not False)    # True
print(not True)     # False

is_admin = False
if not is_admin:
    print("Access denied for non-administrators.")
else:
    print("Welcome, Administrator!")


print("\n" + "=" * 55)
print("8. EXTRA ESSENTIALS (not in the original notes)")
print("=" * 55)

# --- 8.1 Chained comparisons ---
# Python lets you chain comparisons in a way that reads like math.
# This is equivalent to: 0 < age and age < 18

age = 15
print(0 < age < 18)  # True -> "teenager-range" check in one line

# --- 8.2 == vs is ---
# ==  compares VALUE (do these look the same?)
# is  compares IDENTITY (are these literally the same object in memory?)
# This trips up a lot of beginners, especially with lists.

a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)  # True  -> same contents
print(a is b)  # False -> different objects in memory

# The one place you SHOULD use 'is' is when comparing to None:
value = None
print(value is None)   # Correct, Pythonic way
# print(value == None) # Works, but 'is None' is the convention

# --- 8.3 Ternary (conditional) expressions ---
# A compact one-line if/else that produces a value instead of
# running a statement block. Syntax:
#   value_if_true if condition else value_if_false

age = 20
status = "adult" if age >= 18 else "minor"
print(status)  # adult

# --- 8.4 any() and all() ---
# Handy when checking truthiness across a collection of values.
# any() -> True if AT LEAST ONE item is truthy
# all() -> True only if EVERY item is truthy

scores = [60, 75, 90]
print(all(score >= 50 for score in scores))  # True, everyone passed
print(any(score >= 90 for score in scores))  # True, at least one scored 90+

# --- 8.5 Boolean is a subtype of int ---
# True behaves like 1, and False behaves like 0. This can be
# surprising, but it's occasionally useful (e.g. summing booleans
# to count how many are True).

print(True + True)               # 2
print(sum([True, False, True]))  # 2, counts the True values

print("\nDone! Run this file anytime to refresh these concepts.")
