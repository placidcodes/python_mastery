# Python Strings — Complete Beginner's Notes
> Source: FreeCodeCamp + extras

---

## 1. What is a String?

A **string** is a sequence of characters wrapped in single or double quotation marks. Both styles work identically.

```python
my_str_1 = "Hello"
my_str_2 = 'World'
```

**Multi-line strings** use triple quotes:
```python
my_str_3 = """Multiline
string"""
my_str_4 = '''Another
multiline
string'''
```

**Mixing quote types** to avoid conflicts:
```python
msg   = "It's a sunny day"          # single quote inside → wrap with double
quote = 'She said, "Hello World!"'  # double quote inside → wrap with single
```

**Escaping** with a backslash `\`:
```python
msg   = 'It\'s a sunny day'
quote = "She said, \"Hello World!\""
```

---

## 2. Basic String Info

```python
my_str = "Hello world"

len(my_str)          # 11  — number of characters (including spaces)

"Hello" in my_str    # True  — 'in' checks if a substring exists
"hey"   in my_str    # False
```

---

## 3. Indexing

Every character has a numbered position called an **index**, starting at `0`. Python also supports **negative indexing** from the end.

```
  H  e  l  l  o     w  o  r  l  d
  0  1  2  3  4  5  6  7  8  9  10
-11-10 -9 -8 -7 -6 -5 -4 -3 -2 -1
```

```python
my_str = "Hello world"
my_str[0]    # 'H'  — first character
my_str[6]    # 'w'
my_str[-1]   # 'd'  — last character
my_str[-4]   # 'o'
```

Access uses square brackets `[]`. Trying to access an index that doesn't exist raises an `IndexError`.

---

## 4. Strings are Immutable

**Immutable** means you cannot change individual characters after the string is created. You *can* reassign a variable to a completely new string.

```python
greeting = "hi"
greeting = "hello"   # ✅ Reassignment is fine
# greeting[0] = "H"  # ❌ TypeError — direct modification not allowed
```

> Other immutable types in Python: `int`, `float`, `bool`, `tuple`, `range`

---

## 5. String Concatenation

Join strings with the `+` operator:

```python
first = "Hello"
last  = "World"
print(first + " " + last)   # Hello World
```

You **cannot** add a string and a number directly — convert the number first:

```python
name = "Alice"
age  = 25
print(name + " " + str(age))   # Alice 25
```

**Augmented assignment** (`+=`) appends to an existing string:
```python
msg  = "Hello"
msg += " World"
print(msg)   # Hello World
```

**Repeat** a string with `*`:
```python
print("ha" * 3)   # hahaha
```

---

## 6. F-Strings (String Interpolation) ⭐ Recommended

Prefix a string with `f` and embed variables or expressions inside `{}`:

```python
name = "John"
age  = 27
print(f"My name is {name} and I am {age} years old.")

num1, num2 = 5, 10
print(f"The sum of {num1} and {num2} is {num1 + num2}.")

price = 9.5
print(f"Price: ${price:.2f}")   # Price: $9.50  (2 decimal places)
```

> F-strings (introduced in Python 3.6) are the modern, preferred way to embed values in strings.

---

## 7. String Slicing

Extract a portion of a string without modifying the original.

**Syntax:** `string[start : stop : step]`

| Part | Meaning | Default |
|------|---------|---------|
| `start` | Index to begin (inclusive) | `0` |
| `stop` | Index to end (exclusive) | end of string |
| `step` | How many characters to skip | `1` |

```python
s = "Hello world"

s[1:4]      # 'ell'        — indices 1, 2, 3 (stop is excluded)
s[:7]       # 'Hello w'    — from start up to index 6
s[6:]       # 'world'      — from index 6 to end
s[:]        # 'Hello world'— whole string (copy)
s[0:11:2]   # 'Hlwrd'      — every 2nd character
s[::-1]     # 'dlrow olleH'— reversed string
```

---

## 8. Common String Methods

Methods are called on a string using **dot notation**: `string.method()`. They always return a *new* string — the original is unchanged.

### Case Conversion

| Method | Example | Result |
|--------|---------|--------|
| `.upper()` | `"hello".upper()` | `"HELLO"` |
| `.lower()` | `"HELLO".lower()` | `"hello"` |
| `.capitalize()` | `"hello world".capitalize()` | `"Hello world"` |
| `.title()` | `"hello world".title()` | `"Hello World"` |
| `.swapcase()` | `"Hello".swapcase()` | `"hELLO"` |

### Whitespace

```python
s = "  hello world  "
s.strip()    # "hello world"   — removes both sides
s.lstrip()   # "hello world  " — removes left only
s.rstrip()   # "  hello world" — removes right only
```

### Search & Replace

```python
s = "hello world"
s.replace("hello", "hi")   # "hi world"
s.find("world")             # 6   (index of first match, -1 if not found)
s.index("world")            # 6   (like find, but raises ValueError if missing)
s.count("o")                # 2
```

### Split & Join

```python
"hello world".split()        # ['hello', 'world']   (splits on whitespace)
"a,b,c".split(",")           # ['a', 'b', 'c']

" ".join(["hello", "world"]) # "hello world"
"-".join(["a", "b", "c"])    # "a-b-c"
```

### Boolean Checks

```python
s = "hello world"
s.startswith("hello")    # True
s.endswith("world")      # True
s.isupper()              # False
s.islower()              # True
"12345".isdigit()        # True  — all digits
"hello".isalpha()        # True  — all letters
"hello123".isalnum()     # True  — letters and/or digits
"   ".isspace()          # True  — only whitespace
```

### Padding & Alignment

```python
"hi".center(10)          # "    hi    "
"hi".ljust(10, "-")      # "hi--------"
"hi".rjust(10, "-")      # "--------hi"
"42".zfill(5)            # "00042"  (pad with leading zeros)
```

---

## 9. Escape Characters

Special sequences beginning with a backslash `\`:

| Sequence | Meaning |
|----------|---------|
| `\n` | New line |
| `\t` | Tab |
| `\\` | Literal backslash |
| `\"` | Literal double quote |
| `\'` | Literal single quote |

```python
print("Line 1\nLine 2")   # prints on two lines
print("col1\tcol2")       # prints with a tab gap
```

**Raw strings** (`r"..."`) treat all backslashes as literal — great for file paths:
```python
path = r"C:\Users\Name\Documents"
print(path)   # C:\Users\Name\Documents
```

---

## 10. The `.format()` Method (Older Style)

```python
"My name is {} and I am {} years old.".format("Alice", 30)
# "My name is Alice and I am 30 years old."

"Pi is approximately {:.4f}".format(3.14159265)
# "Pi is approximately 3.1416"
```

> F-strings are preferred in modern Python, but `.format()` is still widely used.

---

## 11. Type Conversion

```python
# Other types → string
str(42)       # "42"
str(3.14)     # "3.14"
str(True)     # "True"

# String → number (the string must contain a valid number)
int("42")     # 42
float("3.14") # 3.14
```

---

## 12. Iterating Over a String

Strings are **iterable** — you can loop over every character:

```python
for char in "Hello":
    print(char)   # H, e, l, l, o  (one per line)

# Get both the index and character with enumerate():
for index, char in enumerate("Hello"):
    print(index, char)
# 0 H
# 1 e
# 2 l
# ...
```

---

## 13. Useful Built-in Functions

```python
len("Hello")        # 5       — number of characters
min("hello")        # 'e'     — smallest character (by ASCII value)
max("hello")        # 'o'     — largest character (by ASCII value)
sorted("hello")     # ['e', 'h', 'l', 'l', 'o']
list("hello")       # ['h', 'e', 'l', 'l', 'o']
ord("A")            # 65      — Unicode code point of the character
chr(65)             # 'A'     — character from a code point
```

---

## Quick Reference Cheat Sheet

```
Creation        "text"  'text'  """text"""  f"text {var}"
Length          len(s)
Index           s[0]  s[-1]
Slice           s[start:stop:step]
Concatenate     s1 + s2     s * 3
Contains        "x" in s
Case            .upper()  .lower()  .capitalize()  .title()  .swapcase()
Trim            .strip()  .lstrip()  .rstrip()
Search          .find()  .index()  .count()  .startswith()  .endswith()
Modify          .replace(old, new)
Split/Join      .split(sep)   sep.join(list)
Check           .isdigit()  .isalpha()  .isalnum()  .islower()  .isupper()
Pad             .center()  .ljust()  .rjust()  .zfill()
Convert         str(x)   int(s)   float(s)
```
