# List Comprehensions: build a new list in one readable line.
# Syntax: [expression for item in iterable if condition]

# Classic loop: build a list of squares
squares = []
for x in range(1, 6):
    squares.append(x * x)
print(squares)
# [1, 4, 9, 16, 25]

# Same result as a list comprehension
squares = [x * x for x in range(1, 6)]
print(squares)
# [1, 4, 9, 16, 25]

# Filtering with an if clause at the end
evens = [x for x in range(10) if x % 2 == 0]
print(evens)
# [0, 2, 4, 6, 8]

# Transforming strings
words = ["python", "is", "fun"]
upper_words = [w.upper() for w in words]
print(upper_words)
# ['PYTHON', 'IS', 'FUN']

# Conditional expression (ternary) in the output part
labels = ["even" if x % 2 == 0 else "odd" for x in range(4)]
print(labels)
# ['even', 'odd', 'even', 'odd']

# Nested loops: flatten a list of lists
matrix = [[1, 2, 3], [4, 5, 6]]
flat = [value for row in matrix for value in row]
print(flat)
# [1, 2, 3, 4, 5, 6]

# Dict comprehension
lengths = {word: len(word) for word in words}
print(lengths)
# {'python': 6, 'is': 2, 'fun': 3}

# Set comprehension (duplicates removed automatically)
unique_lengths = {len(word) for word in words}
print(unique_lengths)
# {2, 3, 6}

# Generator expression: same syntax with (), produces values lazily
total = sum(x * x for x in range(1000))
print(total)
# 332833500

# Keep comprehensions short. If it needs several nested conditions,
# a regular for loop is clearer.
