# Generator in Python is a special type of iterator that produces values one at a time instead of storing all values in memory.
# Generators are useful when working with large datasets because they are memory-efficient.

def numbers():
    print("First")
    yield 10

    print("Second")
    yield 20

    print("Third")
    yield 30

gen = numbers()

print(next(gen))
# First
# 10
print(next(gen))
# Second
# 20
print(next(gen))
# Third
# 30
# print(next(gen)) # StopIteration Error

# Generator Expressions
numbers = (x * x for x in range(5))
print(numbers)
# <generator object <genexpr> at 0x0000022B5B62C580>
print(type(numbers))
# <class 'generator'>

for num in numbers:
    print(num)
# 0
# 1
# 4
# 9
# 16

# List vs Generator
# Feature	        List	                            Generator
# Memory	        Stores all values	                Produces values on demand
# Execution	        Creates all values immediately	    Lazy execution
# Access	        Supports indexing	                No direct indexing
# Iteration	        Can iterate multiple times	        Usually consumed once
# Performance	    Useful for smaller datasets	        Useful for large datasets

# Imagine generating one million numbers.
# Using List: 
def get_numbers():
    return [x for x in range(1000000)]
# All one million numbers are stored in memory.

# Using a generator
def get_numbers():
    for x in range(1000000):
        yield x
for num in get_numbers():
    print(num)
# Numbers are generated one at a time
