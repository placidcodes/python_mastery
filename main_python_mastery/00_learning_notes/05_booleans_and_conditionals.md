# Booleans and Conditionals

> Personal learning notes — Source: FreeCodeCamp
> Topic: Python Booleans & Conditionals

## 1. Comparison Operators

Comparison operators compare two values and always return a boolean (`True` or `False`).

| Operator | Name                  | Description                                              |
|----------|-----------------------|------------------------------------------------------------|
| `==`     | Equal                 | Checks if two values are equal                              |
| `!=`     | Not equal             | Checks if two values are not equal                          |
| `>`      | Greater than          | Checks if the left value is greater than the right          |
| `<`      | Less than             | Checks if the left value is less than the right             |
| `>=`     | Greater than or equal | Checks if the left value is greater than or equal to right  |
| `<=`     | Less than or equal    | Checks if the left value is less than or equal to right     |

```python
print(5 == 5)   # True
print(7 > 10)   # False
```

## 2. The `if` Statement

```python
if condition:
    pass  # code to execute if condition is True
```

- `if` statements start with the `if` keyword.
- `condition` is any expression that evaluates to `True` or `False`, followed by a colon (`:`).
- The body is a **code block** — defined by indentation (4 spaces is the Python style guide convention).
- `pass` is a placeholder that does nothing; useful where an empty block isn't allowed.

```python
age = 18
if age >= 18:
    print('You are an adult')  # You are an adult
```

If the condition is `False`, the block is simply skipped — nothing happens.

## 3. `if...else`

```python
if condition:
    pass  # runs if condition is True
else:
    pass  # runs if condition is False
```

```python
age = 12
if age >= 18:
    print('You are an adult')
else:
    print('You are not an adult yet')  # You are not an adult yet
```

**Watch out:** nothing can sit between the `if` block and its matching `else` — doing so raises a `SyntaxError`.

## 4. `elif` (else if)

Use `elif` to check multiple conditions in order. Python evaluates them top to bottom and stops at the first one that's `True`. You can chain as many `elif`s as needed, and the final `else` is optional.

```python
age = 12
if age >= 18:
    print('You are an adult')
elif age >= 13:
    print('You are a teenager')
else:
    print('You are a child')  # You are a child
```

## 5. Nested `if` Statements

```python
is_citizen = True
age = 25

if is_citizen:
    if age >= 18:
        print('You are eligible to vote')  # You are eligible to vote
else:
    print('You are not eligible to vote')
```

## 6. Truthy and Falsy Values

Every value in Python has a built-in sense of `True`-ness or `False`-ness when used in a logical context.

**Falsy values:**
- `None`
- `False`
- `0` (int zero)
- `0.0` (float zero)
- `""` (empty string)
- `[]`, `{}`, `()`, `set()` (empty collections — essential addition!)

Everything else (non-zero numbers, non-empty strings/lists/etc.) is **truthy**.

Use the built-in `bool()` function to check directly:

```python
print(bool(0))      # False
print(bool("hi"))   # True
print(bool([]))     # False
```

## 7. Boolean Operators: `and`, `or`, `not`

### `and` (short-circuit operator)
Returns the **first** operand if it's falsy, otherwise returns the **second** operand. Both sides must be truthy for the result to be truthy.

```python
is_citizen = True
age = 25
print(is_citizen and age)  # 25

if is_citizen and age >= 18:
    print('You are eligible to vote')
```

"Short-circuiting" means Python evaluates left to right and stops as soon as the final result is certain.

### `or` (short-circuit operator)
Returns the **first** operand if it's truthy, otherwise returns the **second** operand. Only one side needs to be truthy for the result to be truthy.

```python
age = 19
is_student = True
if age < 18 or is_student:
    print('You are eligible for a student discount')
```

### `not`
Takes a single operand and inverts its boolean value — truthy becomes `False`, falsy becomes `True`. Unlike `and`/`or`, `not` always returns a real `True`/`False`.

```python
print(not '')      # True
print(not 'Hello') # False

is_admin = False
if not is_admin:
    print('Access denied for non-administrators.')
```

## 8. Extra Essentials (beyond the original FreeCodeCamp notes)

These are concepts you'll bump into very quickly once you start writing real conditional logic — worth knowing now.

### 8.1 Chained Comparisons
Python allows math-like chaining:

```python
age = 15
print(0 < age < 18)  # True — equivalent to: 0 < age and age < 18
```

### 8.2 `==` vs `is`
- `==` compares **value** ("do these look the same?")
- `is` compares **identity** ("are these the exact same object in memory?")

```python
a = [1, 2, 3]
b = [1, 2, 3]
print(a == b)  # True
print(a is b)  # False — different objects, same content
```

Use `is` (not `==`) when comparing to `None`:

```python
value = None
if value is None:
    print("No value set")
```

### 8.3 Ternary (Conditional) Expressions
A compact one-liner that produces a *value*, instead of running a block:

```python
age = 20
status = "adult" if age >= 18 else "minor"
```

### 8.4 `any()` and `all()`
Useful when checking truthiness across a collection:

```python
scores = [60, 75, 90]
print(all(score >= 50 for score in scores))  # True — everyone passed
print(any(score >= 90 for score in scores))  # True — at least one scored 90+
```

### 8.5 Booleans Are a Subtype of `int`
`True` behaves like `1`, and `False` behaves like `0`. Occasionally handy for counting:

```python
print(sum([True, False, True]))  # 2 — counts the True values
```

## Quick Reference Summary

- Comparisons (`==`, `!=`, `>`, `<`, `>=`, `<=`) → return booleans.
- `if` / `elif` / `else` → control which block of code runs.
- Indentation defines code blocks — be consistent (4 spaces).
- Falsy: `None`, `False`, `0`, `0.0`, `""`, empty collections. Everything else is truthy.
- `and` / `or` return one of their *operands* (not always `True`/`False`); `not` always returns a strict boolean.
- Prefer `is None` over `== None`.
- Ternary expressions and `any()`/`all()` make conditional code more concise once you're comfortable with the basics.
