"""
=====================================================
 FUNCTIONS
 Source: FreeCodeCamp (personal notes, polished by Claude)
=====================================================

This file is meant to be run top to bottom with:
    python 07_functions.py
"""

print("=" * 55)
print("1. DEFINING AND CALLING A FUNCTION")
print("=" * 55)


def greet():
    print("Hello!")


greet()


print("\n" + "=" * 55)
print("2. PARAMETERS AND ARGUMENTS")
print("=" * 55)


def greet_name(name):
    print(f"Hello, {name}!")


greet_name("Romeo")


print("\n" + "=" * 55)
print("3. return VS print")
print("=" * 55)


def add(a, b):
    return a + b


result = add(2, 3)
print(result)  # 5

# A function with no explicit return gives back None
def no_return():
    pass


print(no_return())  # None


print("\n" + "=" * 55)
print("4. DEFAULT PARAMETER VALUES")
print("=" * 55)


def greet_default(name="friend"):
    print(f"Hello, {name}!")


greet_default()          # Hello, friend!
greet_default("Romeo")   # Hello, Romeo!


print("\n" + "=" * 55)
print("5. KEYWORD ARGUMENTS")
print("=" * 55)


def describe(name, age):
    print(f"{name} is {age} years old")


describe(age=25, name="Romeo")  # order doesn't matter with keywords


print("\n" + "=" * 55)
print("6. *args -- VARIABLE POSITIONAL ARGUMENTS")
print("=" * 55)


def total(*numbers):
    print(type(numbers))  # numbers is a tuple
    return sum(numbers)


print(total(1, 2, 3))       # 6
print(total(10, 20, 30, 40))  # 100


print("\n" + "=" * 55)
print("7. **kwargs -- VARIABLE KEYWORD ARGUMENTS")
print("=" * 55)


def profile(**details):
    print(type(details))  # details is a dict
    print(details)


profile(name="Romeo", role="developer")


print("\n" + "=" * 55)
print("8. SCOPE: LOCAL VS GLOBAL")
print("=" * 55)


def my_func():
    x = 10  # local to my_func
    print(x)


my_func()
# print(x)  # would raise NameError -- x doesn't exist outside my_func

counter = 0


def increment():
    global counter
    counter += 1


increment()
print(counter)  # 1


print("\n" + "=" * 55)
print("9. DOCSTRINGS")
print("=" * 55)


def add_documented(a, b):
    """Return the sum of a and b."""
    return a + b


print(add_documented.__doc__)  # Return the sum of a and b.


print("\n" + "=" * 55)
print("10. FUNCTIONS ARE FIRST-CLASS OBJECTS")
print("=" * 55)


def shout(text):
    return text.upper()


say = shout  # assign the function itself, no parentheses
print(say("hello"))  # HELLO

print("\nDone! Run this file anytime to refresh these concepts.")
