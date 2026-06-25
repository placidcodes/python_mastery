# DATA TYPES (Python Basics)

A data type describes the kind of value a variable holds — for example, a whole number, a decimal, a sequence of characters, or a true/false value. Python automatically infers the data type when you assign a value, so you don't need to declare it explicitly.

---

## COMMON DATA TYPES

### Integer (`int`)

A whole number with no decimal point. Can be positive, negative, or zero.

```python
my_integer = 10
print("Integer:", my_integer)  # Integer: 10
```

### Float (`float`)

A number with a decimal point.

```python
my_float = 4.50
print("Float:", my_float)  # Float: 4.5
```

### String (`str`)

A sequence of characters enclosed in single or double quotes.

```python
my_string = "hello"
print("String:", my_string)  # String: hello
```

### Boolean (`bool`)

Represents one of two values: `True` or `False`. Booleans are the result of comparisons and conditions.

```python
my_boolean = True
print("Boolean:", my_boolean)  # Boolean: True
```

### List (`list`)

An ordered, **mutable** collection. Can hold mixed data types. "Mutable" means you can change, add, or remove items after creation.

```python
my_list = [22, "Hello world", 3.14, True]
print("List:", my_list)  # List: [22, 'Hello world', 3.14, True]
```

### Tuple (`tuple`)

An ordered, **immutable** collection enclosed in parentheses. "Immutable" means it cannot be changed after creation.

```python
my_tuple = (7, "hello", 8.5)
print("Tuple:", my_tuple)  # Tuple: (7, 'hello', 8.5)
```

### Set (`set`)

An **unordered** collection of **unique** elements. Duplicate values are automatically removed.

```python
my_set = {7, "hello", 8.5, 7}  # The duplicate 7 is removed
print("Set:", my_set)  # Set: {8.5, 7, 'hello'} (order may vary)
```

### Dictionary (`dict`)

A collection of **key-value pairs** enclosed in curly braces. Keys must be unique; values can be any data type.

```python
my_dict = {"name": "Alice", "age": 22}
print("Dictionary:", my_dict)  # Dictionary: {'name': 'Alice', 'age': 22}
```

### Range (`range`)

Represents a sequence of numbers. Commonly used in loops.

```python
my_range = range(5)
print("Range:", my_range)                # Range: range(0, 5)
print("Range as list:", list(my_range))  # Range as list: [0, 1, 2, 3, 4]
```

### None (`NoneType`)

Represents the **absence of a value**. Often used as a default or placeholder.

```python
my_none = None
print("None:", my_none)  # None: None
```

---

## THE type() FUNCTION

`type()` returns the data type (class) of a variable.

```python
developer = "Devin"
score = 42

print(type(developer))  # <class 'str'>
print(type(score))      # <class 'int'>
```

---

## THE isinstance() FUNCTION

`isinstance()` checks whether a variable belongs to a specific data type (or set of types).

**Syntax:** `isinstance(object, classinfo)`

Returns `True` if the object matches, otherwise `False`.

```python
# Basic check
account_balance = 12
print(isinstance(account_balance, int))      # True

# A string "12" is NOT an int
print(isinstance("12", int))                 # False

# Checking against multiple types at once
temperature = 36.6
print(isinstance(temperature, (int, float))) # True — matches float
```

---

## type() vs isinstance()

| | `type()` | `isinstance()` |
|---|---|---|
| Exact match only | Yes | No |
| Supports inheritance (subclasses) | No | Yes |
| Preferred in real-world Python | Rarely | Yes |

```python
# bool is a subclass of int in Python
print(type(True) == int)      # False (type() is strict)
print(isinstance(True, int))  # True  (isinstance() catches subclasses)
```

In real-world Python, `isinstance()` is almost always preferred because it handles inheritance correctly.

---

## TYPE CONVERSION (CASTING)

You can convert between types using built-in functions.

```python
# int() — converts to integer (truncates decimals, does not round)
print(int(3.9))     # 3
print(int("42"))    # 42

# float() — converts to float
print(float(5))     # 5.0
print(float("3.14")) # 3.14

# str() — converts to string
print(str(100))     # 100
print(str(3.14))    # 3.14

# bool() — converts to boolean
# Falsy values: 0, 0.0, "", None, [], {}, ()
# Everything else is truthy
print(bool(0))       # False
print(bool(1))       # True
print(bool(""))      # False
print(bool("hello")) # True
```
