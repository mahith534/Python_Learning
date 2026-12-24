# Pythonic Loops: idiomatic ways to loop in Python.
# Already covered: for/while, range, nested loops, break/continue, while-else (6_Loops.py)
# and enumerate (17_Iterators.py). This file covers the rest.

fruits = ["apple", "banana", "cherry"]

# zip: loop over several sequences side by side (stops at the shortest)
names = ["Sally", "Speed"]
scores = [90, 75, 60]
for name, score in zip(names, scores):
    print(f"{name}: {score}")
# Sally: 90
# Speed: 75

# reversed: iterate backwards without making a copy
for fruit in reversed(fruits):
    print(fruit)
# cherry
# banana
# apple

# Loop directly over a dict's items
prices = {"apple": 0.5, "banana": 0.25}
for item, price in prices.items():
    print(item, price)
# apple 0.5
# banana 0.25

# Unpacking nested data in the loop header
points = [(1, 2), (3, 4)]
for x, y in points:
    print(x + y)
# 3
# 7

# The else rule from 6_Loops.py works the same for 'for' loops.

# Built-ins that replace explicit loops
numbers = [2, 4, 6, 7]
print(any(n % 2 == 1 for n in numbers))   # True: at least one odd number
print(all(n > 0 for n in numbers))        # True: every number is positive
# True
# True
