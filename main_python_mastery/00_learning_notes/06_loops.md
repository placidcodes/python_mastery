# Loops

> Personal learning notes — Source: FreeCodeCamp
> Topic: Python Loops

## 1. The `for` Loop

Used to iterate over a sequence (list, tuple, string, range, dict, etc.).

```python
for item in [1, 2, 3]:
    print(item)
```

## 2. `range()`

Generates a sequence of numbers. Doesn't create a full list in memory — it's lazy.

```python
range(5)          # 0, 1, 2, 3, 4
range(2, 5)       # 2, 3, 4
range(0, 10, 2)   # 0, 2, 4, 6, 8  (start, stop, step)
```

```python
for i in range(5):
    print(i)
```

## 3. The `while` Loop

Repeats as long as a condition is `True`. Useful when you don't know in advance how many iterations you need.

```python
count = 0
while count < 3:
    print(count)
    count += 1
```

**Watch out:** forgetting to update the condition variable causes an **infinite loop**.

## 4. `break` and `continue`

- `break` — exits the loop immediately.
- `continue` — skips the rest of the current iteration and moves to the next.

```python
for i in range(10):
    if i == 5:
        break        # stop entirely at 5
    if i % 2 == 0:
        continue     # skip even numbers
    print(i)         # prints 1, 3
```

## 5. `else` on Loops (often missed)

Both `for` and `while` support an `else` block — it runs only if the loop completes **without** hitting a `break`.

```python
for i in range(5):
    if i == 10:
        break
else:
    print("Loop finished without break")  # this runs
```

## 6. `enumerate()`

Gives you both the index and the value while looping — avoids manual counters.

```python
fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(index, fruit)
```

## 7. Looping Over Dictionaries

```python
person = {"name": "Romeo", "age": 25}

for key in person:              # keys only
    print(key)

for key, value in person.items():  # key + value
    print(key, value)
```

## 8. Nested Loops

A loop inside another loop. Common for grids, matrices, and combinations.

```python
for i in range(2):
    for j in range(2):
        print(i, j)
```

`break` only exits the **innermost** loop it's written in.

## 9. `zip()` — Looping Over Multiple Sequences Together

```python
names = ["Romeo", "Alex"]
scores = [90, 85]

for name, score in zip(names, scores):
    print(name, score)
```

## 10. List/Loop Performance Note

A `for` loop with `.append()` works, but a **list comprehension** (covered in topic 11) is usually faster and more Pythonic for simple transformations. Don't worry about this yet — just note it's coming.

## Quick Reference Summary

- `for` loops iterate over sequences; `range()` generates numbers lazily.
- `while` loops run based on a condition — watch for infinite loops.
- `break` exits the loop entirely; `continue` skips to the next iteration.
- Loop `else` runs only if no `break` occurred.
- `enumerate()` gives index + value; `.items()` gives key + value for dicts.
- `zip()` lets you loop over multiple sequences in parallel.
