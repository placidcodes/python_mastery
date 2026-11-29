# Python Numbers & Mathematical Operations

> **Source:** FreeCodeCamp | **Author:** Placid  
> **Topic:** Numeric Data Types, Arithmetic Operators, and Built-in Math Tools

---

## Table of Contents

1. [Integers](#1-integers)
2. [Floats](#2-floats)
3. [Mixing Integers and Floats](#3-mixing-integers-and-floats)
4. [Special Arithmetic Operators](#4-special-arithmetic-operators)
5. [Floating-Point Precision](#5-floating-point-precision)
6. [Type Conversion (Casting)](#6-type-conversion-casting)
7. [Built-in Math Functions](#7-built-in-math-functions)
8. [The `math` Module](#8-the-math-module)
9. [Operator Precedence](#9-operator-precedence)
10. [Augmented Assignment Operators](#10-augmented-assignment-operators)
11. [Special Numeric Values](#11-special-numeric-values)
12. [Quick Reference](#12-quick-reference)

---

## 1. Integers

**Integers** (`int`) are whole numbers — no decimal points. They can be positive or negative, and there is no size limit in Python.

```python
my_int_1 = 56
my_int_2 = -4

print(type(my_int_1))  # <class 'int'>
```

### Basic Arithmetic with Integers

```python
a = 56
b = 12

print(a + b)   # 68   — Addition
print(a - b)   # 44   — Subtraction
print(a * b)   # 672  — Multiplication
print(a / b)   # 4.666666666666667  ← Division ALWAYS returns a float
```

> **Note:** Even when two integers divide evenly (e.g. `10 / 2`), the result is `5.0` — a float, not an int. Use `//` (floor division) if you need an integer result.

---

## 2. Floats

**Floats** (`float`) are numbers with a decimal point, e.g. `3.14`, `-0.5`, `0.0`.

```python
my_float_1 = -12.0
my_float_2 = 4.9

print(type(my_float_1))  # <class 'float'>
```

### Basic Arithmetic with Floats

```python
a = 5.4
b = 12.0

print(a + b)   # 17.4
print(b - a)   # 6.6
print(b * a)   # 64.80000000000001  ← tiny floating-point error (see Section 5)
print(b / a)   # 2.222222222222222
```

---

## 3. Mixing Integers and Floats

When you use an `int` and a `float` together in any operation, Python automatically **converts the result to a float**.

```python
my_int   = 56
my_float = 5.4

result = my_int + my_float

print(result)        # 61.4
print(type(result))  # <class 'float'>
```

**Rule:** int + float → float. Python always promotes to the more precise type.

---

## 4. Special Arithmetic Operators

### Modulo `%`

Returns the **remainder** after division.

```python
print(56 % 12)    # 8   — because 56 = (4 × 12) + 8
print(12.0 % 5.4) # ~1.1999999999999993
```

A common use is checking if a number is even or odd:

```python
print(10 % 2)  # 0  → even
print(11 % 2)  # 1  → odd
```

### Floor Division `//`

Divides two numbers and **rounds DOWN** to the nearest whole number.

```python
print(56 // 12)    # 4     — integer result
print(12.0 // 5.4) # 2.0   — still a float if either operand is a float
print(7 // 2)      # 3     — 3.5 rounded down = 3
print(-7 // 2)     # -4    — -3.5 rounded down = -4  ← watch out!
```

### Exponentiation `**`

Raises a number to the power of another.

```python
print(2 ** 10)    # 1024
print(5.4 ** 12)  # 614787626.1765089
print(9 ** 0.5)   # 3.0   — fractional exponent = square root
```

---

## 5. Floating-Point Precision

Some decimal fractions **cannot be represented exactly** in binary (base-2) — the format computers use to store numbers. This causes tiny rounding errors.

```python
print(0.1 + 0.2)  # 0.30000000000000004  ← not exactly 0.3
```

This is the same reason `1/3` has infinite digits in decimal (`0.333...`). The number gets stored as a close approximation.

**Workarounds:**

```python
# Use round() when you need a clean result for display
print(round(0.1 + 0.2, 2))  # 0.3

# Use the decimal module for financial calculations
from decimal import Decimal
print(Decimal('0.1') + Decimal('0.2'))  # 0.3  ← exact
```

---

## 6. Type Conversion (Casting)

Python lets you convert between numeric types using built-in functions.

### `float()` — Convert to float

```python
my_int = 56
print(float(my_int))  # 56.0
```

### `int()` — Convert to integer

> ⚠️ `int()` **truncates** (cuts off) the decimal — it does **not** round.

```python
print(int(12.9))   # 12  ← not 13!
print(int(-3.9))   # -3  ← moves toward zero, not down
```

### Converting strings

```python
print(int('45'))     # 45
print(float('7.8'))  # 7.8

# You CANNOT do int('7.8') directly — convert to float first:
print(int(float('7.8')))  # 7
```

---

## 7. Built-in Math Functions

These are available without importing anything.

| Function | Purpose | Example | Result |
|---|---|---|---|
| `round(n, d)` | Round to `d` decimal places | `round(3.567, 1)` | `3.6` |
| `abs(n)` | Absolute (positive) value | `abs(-15)` | `15` |
| `pow(b, e)` | Same as `b ** e` | `pow(2, 10)` | `1024` |
| `pow(b, e, m)` | `(b ** e) % m` — modular power | `pow(2, 3, 5)` | `3` |
| `max(...)` | Largest value | `max(3, 7, 1)` | `7` |
| `min(...)` | Smallest value | `min(3, 7, 1)` | `1` |
| `sum(iterable)` | Sum of a list/sequence | `sum([1,2,3])` | `6` |
| `divmod(a, b)` | Returns `(a // b, a % b)` | `divmod(56, 12)` | `(4, 8)` |

```python
print(round(4.798))     # 5
print(abs(-15))         # 15
print(max(3, 7, 1, 9))  # 9
print(sum([10, 20, 30])) # 60
print(divmod(56, 12))   # (4, 8)
```

---

## 8. The `math` Module

For advanced math, import Python's built-in `math` module.

```python
import math

print(math.sqrt(25))       # 5.0        — square root
print(math.pi)             # 3.14159…   — π constant
print(math.e)              # 2.71828…   — Euler's number
print(math.floor(4.9))     # 4          — round down (always)
print(math.ceil(4.1))      # 5          — round up (always)
print(math.factorial(5))   # 120        — 5! = 5×4×3×2×1
print(math.log(100, 10))   # 2.0        — log base 10
print(math.log2(8))        # 3.0        — log base 2
```

> **`math.floor()` vs `//`:** Both round down, but `math.floor()` always returns an `int`, while `//` returns a float if either operand is a float.

---

## 9. Operator Precedence

Python follows **BODMAS / PEMDAS** — the standard mathematical order of operations:

| Priority | Operator(s) | Name |
|---|---|---|
| 1 (highest) | `()` | Parentheses |
| 2 | `**` | Exponentiation |
| 3 | `-x` | Unary minus |
| 4 | `* / // %` | Multiplication, Division, Floor, Modulo |
| 5 (lowest) | `+ -` | Addition, Subtraction |

```python
print(2 + 3 * 4)       # 14   — not 20; * happens before +
print((2 + 3) * 4)     # 20   — parentheses override
print(2 ** 3 ** 2)     # 512  — ** is right-to-left: 2 ** (3 ** 2) = 2 ** 9
```

**When in doubt, use parentheses** to make your intention explicit.

---

## 10. Augmented Assignment Operators

Shorthand to update a variable in place. `x += 5` is the same as `x = x + 5`.

```python
x = 10
x += 5    # x = 15  — add
x -= 3    # x = 12  — subtract
x *= 4    # x = 48  — multiply
x /= 6    # x = 8.0 — divide (result becomes float)
x //= 3   # x = 2.0 — floor divide
x **= 4   # x = 16.0 — exponentiate
x %= 5    # x = 1.0 — modulo
```

### Works on strings too (partly)

```python
greet  = 'Hello'
greet += ' World'   # 'Hello World'   — concatenation
greet  = 'Hello'
greet *= 3          # 'HelloHelloHello' — repetition
```

> Other operators (`-=`, `/=`, etc.) raise a `TypeError` when used with strings.

---

## 11. Special Numeric Values

### Infinity

```python
pos_inf = float('inf')
neg_inf = float('-inf')

print(pos_inf > 1_000_000)   # True
print(math.isinf(pos_inf))   # True
```

### NaN (Not a Number)

Represents an undefined result (e.g. `0 / 0` in some contexts).

```python
nan = float('nan')

print(math.isnan(nan))  # True
print(nan == nan)        # False  ← NaN is NEVER equal to itself
```

### Readable large numbers (underscores)

Python lets you use underscores as visual separators in large numbers — they're ignored by the interpreter.

```python
population    = 60_000_000
price_in_rand = 1_250_000.99

print(population)    # 60000000
print(price_in_rand) # 1250000.99
```

---

## 12. Quick Reference

### Operators

| Operator | Name | Example | Result |
|---|---|---|---|
| `+` | Addition | `5 + 3` | `8` |
| `-` | Subtraction | `5 - 3` | `2` |
| `*` | Multiplication | `5 * 3` | `15` |
| `/` | Division (float) | `5 / 2` | `2.5` |
| `//` | Floor Division | `5 // 2` | `2` |
| `%` | Modulo (remainder) | `5 % 2` | `1` |
| `**` | Exponentiation | `5 ** 2` | `25` |

### Functions

| Function | Purpose | Example | Result |
|---|---|---|---|
| `round(n, d)` | Round to d decimals | `round(3.567, 1)` | `3.6` |
| `abs(n)` | Absolute value | `abs(-7)` | `7` |
| `pow(b, e)` | Power | `pow(2, 10)` | `1024` |
| `max(...)` | Largest value | `max(1, 9, 3)` | `9` |
| `min(...)` | Smallest value | `min(1, 9, 3)` | `1` |
| `sum(iter)` | Sum of iterable | `sum([1,2,3])` | `6` |
| `divmod(a, b)` | Quotient + remainder | `divmod(10, 3)` | `(3, 1)` |
| `int(x)` | Cast to integer (truncates) | `int(3.9)` | `3` |
| `float(x)` | Cast to float | `float(7)` | `7.0` |

### Key Rules to Remember

- `/` **always** returns a float — use `//` for integer division.
- `int()` **truncates**, it does not round (`int(3.9)` → `3`, not `4`).
- int + float → **float** (Python promotes to the more precise type).
- `**` is **right-to-left**: `2 ** 3 ** 2` = `2 ** 9` = `512`.
- Floating-point errors are **normal** — use `round()` or `Decimal` when precision matters.
- Use **underscores** in large numbers for readability: `1_000_000`.
