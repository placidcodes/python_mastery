# Functions

> Personal learning notes — Source: FreeCodeCamp
> Topic: Python Functions

## 1. Defining and Calling a Function

```python
def greet():
    print("Hello!")

greet()  # calling it
```

- `def` starts a function definition.
- The body is indented, just like `if` blocks.
- A function does nothing until it's **called**.

## 2. Parameters and Arguments

```python
def greet(name):       # "name" is a parameter
    print(f"Hello, {name}!")

greet("Romeo")          # "Romeo" is the argument
```

## 3. `return` vs `print`

`print()` just displays something. `return` sends a value **back** to wherever the function was called, so you can store or reuse it.

```python
def add(a, b):
    return a + b

result = add(2, 3)  # result = 5
```

A function without an explicit `return` returns `None`.

## 4. Default Parameter Values

```python
def greet(name="friend"):
    print(f"Hello, {name}!")

greet()          # Hello, friend!
greet("Romeo")   # Hello, Romeo!
```

## 5. Keyword Arguments

You can pass arguments by name, in any order.

```python
def describe(name, age):
    print(f"{name} is {age} years old")

describe(age=25, name="Romeo")
```

## 6. `*args` — Variable Number of Positional Arguments

Collects extra positional arguments into a **tuple**.

```python
def total(*numbers):
    return sum(numbers)

total(1, 2, 3)  # 6
```

## 7. `**kwargs` — Variable Number of Keyword Arguments

Collects extra keyword arguments into a **dictionary**.

```python
def profile(**details):
    print(details)

profile(name="Romeo", role="developer")
# {'name': 'Romeo', 'role': 'developer'}
```

## 8. Scope: Local vs Global

Variables created inside a function are **local** — they don't exist outside it.

```python
def my_func():
    x = 10  # local to my_func
    print(x)

my_func()
print(x)  # NameError: x is not defined
```

Use `global` to modify a global variable from inside a function (use sparingly — it's usually a sign to rethink the design).

```python
counter = 0

def increment():
    global counter
    counter += 1

increment()
print(counter)  # 1
```

## 9. Docstrings

A short description right under the `def` line, wrapped in triple quotes. Good practice for anything beyond trivial functions.

```python
def add(a, b):
    """Return the sum of a and b."""
    return a + b
```

## 10. Functions Are First-Class Objects

Functions can be assigned to variables, passed as arguments, and returned from other functions — this is the foundation for decorators (topic 22) and functional programming (topic 24).

```python
def shout(text):
    return text.upper()

say = shout          # assign the function itself (no parentheses!)
print(say("hello"))  # HELLO
```

## Quick Reference Summary

- `def name(params):` defines a function; call it with `name(args)`.
- `return` sends a value back; a function with no `return` gives `None`.
- Default values make parameters optional.
- `*args` → extra positional args as a tuple. `**kwargs` → extra keyword args as a dict.
- Variables inside a function are local unless declared `global`.
- Functions are objects — they can be passed around like any other value.
