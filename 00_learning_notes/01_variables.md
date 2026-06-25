# VARIABLES (Python Basics)

Variables are used to store data in Python.

Think of a variable as a labeled box that holds a value you can reuse later in your program.

```python
name = "John Doe"
age = 25

print(name)  # John Doe
print(age)   # 25
```

---

## VARIABLE NAMING RULES

### 1. Must start with a letter or underscore

```python
user_name = "Chris"
_user = "Admin"
```

### 2. Cannot start with a number

```python
# 2name = "Chris"  # Invalid - causes a SyntaxError
```

### 3. Can only contain letters, numbers, and underscores

```python
user_age = 20  # Valid
```

### 4. Variable names are case-sensitive

```python
age = 20
Age = 30
AGE = 40

print(age)   # 20
print(Age)   # 30
print(AGE)   # 40
```

---

## NAMING CONVENTIONS

### Use snake_case

Words separated by underscores — this is the Python standard (defined in PEP 8).

```python
first_name = "Chris"
```

### Use descriptive names

Avoid vague names like `x`, `temp`, or `data`.

```python
user_age = 20
```

---

## VARIABLE REASSIGNMENT

Variables can be updated after they are created. The new value simply replaces the old one.

```python
score = 10
print(score)  # 10

score = 15
print(score)  # 15
```

---

## MULTIPLE ASSIGNMENT

### Assign the same value to multiple variables at once

```python
x = y = z = 0
print(x, y, z)  # 0 0 0
```

### Assign different values to multiple variables in one line

```python
a, b, c = 1, 2, 3
print(a, b, c)  # 1 2 3
```

### Swap two variables without a temporary variable

```python
a, b = 10, 20
a, b = b, a
print(a, b)  # 20 10
```

---

## COMMENTS

Comments are notes in your code that Python ignores when running the program.

### Single-line comments

```python
# This is a comment
```

### Multi-line comments (using multiple `#`)

```python
# This is a
# multi-line
# comment
```

### Commenting out code

You can temporarily disable a line by commenting it out:

```python
# print("This line won't run")
```

---

## THE print() FUNCTION

`print()` is used to display output to the console.

```python
print("Python")
```

### Printing variables

```python
name = "Chris"
print(name)  # Chris
```

### Printing multiple values

By default, multiple values are separated by a space.

```python
name = "Chris"
age = 20

print(name, age)  # Chris 20
```

### Printing calculations

```python
print(5)        # 5
print(2 + 3)    # 5
```

### Changing the separator with `sep`

```python
print(name, age, sep=" | ")  # Chris | 20
```

---

## f-STRINGS (Formatted String Literals)

f-strings let you embed variables directly inside a string. They are the most readable and widely used way to format strings in Python (available from Python 3.6+).

```python
name = "Chris"
age = 20

print(f"Hello, {name}!")              # Hello, Chris!
print(f"{name} is {age} years old.")  # Chris is 20 years old.
```

### Expressions inside f-strings

You can perform calculations or call functions directly inside the curly braces:

```python
print(f"In 5 years, {name} will be {age + 5}.")  # In 5 years, Chris will be 25.
```

---

## NEW LINES

Each `print()` call starts on a new line by default.

```python
print("One")
print("Two")
```

### Using `\n` for manual newlines

```python
print("Line 1\nLine 2\nLine 3")
```

---

## THE end PARAMETER

The `end` parameter controls what is printed after a `print()` call. The default is a newline (`"\n"`).

### Replacing the newline with a space

```python
print("Hello", end=" ")
print("World")  # Hello World
```

### Printing a blank line

```python
print()
```

### Custom separators between print() calls

```python
print("Apples", end=", ")
print("Bananas", end=", ")
print("Oranges")  # Apples, Bananas, Oranges
```
