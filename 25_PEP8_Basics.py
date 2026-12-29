# PEP 8: the official Python style guide. Readable code follows the same conventions.
# Full guide: https://peps.python.org/pep-0008/

# 1. Indentation: 4 spaces per level, never tabs
def greet(name):
    if name:
        print(f"Hello, {name}")

# 2. Line length: aim for 79 characters (72 for comments and docstrings)
# Break long lines inside parentheses
total = (
    1000
    + 2000
    + 3000
)
print(total)
# 6000

# 3. Naming conventions
MAX_RETRIES = 3                 # constants: UPPER_SNAKE_CASE
user_name = "Sally"             # variables and functions: snake_case
class ShoppingCart:             # classes: CapWords
    pass

# 4. Imports: one per line, at the top of the file, grouped
# import os
# import sys
# from collections import Counter

# 5. Whitespace
x = 1                           # inline comments: at least 2 spaces before the '#'
print([1, 2, 3])                # no space just inside brackets
# Bad:  print( [1, 2, 3] )
# Bad:  x=1 ;  print(x ,x)     (no spaces inside brackets, no space before ',', no ';')
# Use spaces around binary operators: a + b, not a+b   (except inside keyword arguments)
def area(width, height=1):      # no spaces around = for default arguments
    return width * height

# 6. Blank lines: 2 around top-level functions and classes, 1 between methods
def first():
    pass


def second():
    pass

# 7. Comparisons to singletons use 'is' / 'is not'
value = None
if value is None:               # Good
    print("no value")
# Bad: if value == None:

# Prefer 'x not in y' over 'not x in y'
items = [1, 2]
if 3 not in items:              # Good
    print("3 is missing")
# 3 is missing

# 8. Boolean checks: don't compare to True/False
flag = True
if flag:                        # Good
    print("flag is on")
# Bad: if flag == True:

# Tools that check PEP 8 for you: pycodestyle, flake8, and auto-formatters like black.
