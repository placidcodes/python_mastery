"""
=====================================================
 LOOPS
 Source: FreeCodeCamp (personal notes, polished by Claude)
=====================================================

This file is meant to be run top to bottom with:
    python 06_loops.py
"""

print("=" * 55)
print("1. THE for LOOP")
print("=" * 55)

for item in [1, 2, 3]:
    print(item)


print("\n" + "=" * 55)
print("2. range()")
print("=" * 55)

# range(stop)
for i in range(5):
    print(i)  # 0 1 2 3 4

# range(start, stop)
for i in range(2, 5):
    print(i)  # 2 3 4

# range(start, stop, step)
for i in range(0, 10, 2):
    print(i)  # 0 2 4 6 8


print("\n" + "=" * 55)
print("3. THE while LOOP")
print("=" * 55)

count = 0
while count < 3:
    print(count)
    count += 1  # DON'T forget this line -- skipping it causes an infinite loop


print("\n" + "=" * 55)
print("4. break AND continue")
print("=" * 55)

for i in range(10):
    if i == 5:
        break        # stop the loop entirely once i reaches 5
    if i % 2 == 0:
        continue     # skip even numbers, go to next iteration
    print(i)         # prints 1, 3


print("\n" + "=" * 55)
print("5. else ON LOOPS (easy to miss)")
print("=" * 55)

# Runs only if the loop completes WITHOUT hitting a break
for i in range(5):
    if i == 10:
        break
else:
    print("Loop finished without break")  # this runs

for i in range(5):
    if i == 3:
        break
else:
    print("This will NOT print, because break happened")


print("\n" + "=" * 55)
print("6. enumerate()")
print("=" * 55)

fruits = ["apple", "banana", "cherry"]
for index, fruit in enumerate(fruits):
    print(index, fruit)


print("\n" + "=" * 55)
print("7. LOOPING OVER DICTIONARIES")
print("=" * 55)

person = {"name": "Romeo", "age": 25}

for key in person:
    print(key)  # name, age

for key, value in person.items():
    print(key, value)


print("\n" + "=" * 55)
print("8. NESTED LOOPS")
print("=" * 55)

for i in range(2):
    for j in range(2):
        print(i, j)  # (0,0) (0,1) (1,0) (1,1)


print("\n" + "=" * 55)
print("9. zip() -- LOOPING OVER MULTIPLE SEQUENCES")
print("=" * 55)

names = ["Romeo", "Alex"]
scores = [90, 85]

for name, score in zip(names, scores):
    print(name, score)

print("\nDone! Run this file anytime to refresh these concepts.")
