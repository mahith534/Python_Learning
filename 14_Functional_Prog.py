# Pure Function: Same Input, Same Output
def add(a, b):
    return a + b
print(add(10, 20))  # 30
print(add(10, 20))  # 30
print(add(5, 5))    # 10
# Depends only on inputs, always produces the same output for the same inputs.
# Doesn't modify external variables, Doesn't interact with files, databases, or other external systems.

# Impure Function: Output depends on External State, Not just args, produces side effects by modifying with something outside its local compute.
total = 100

def add(amount):
    global total
    total += amount
    return total

print(add(10))  # 110, function is modifying global var. So, calling it again will cause different output.
print(add(10))  # 120

# Similarily, modifying a list, printing inside a function, are also impure functions

# Functional Prog, is a prog paradigm where we build apps by composing functions and minimizing changes to data and shared state.
# Predictable, Reusable, Easy to test, Easier to maintain, Less dependent on shared mutable state

# Traditional
numbers = [1, 2, 3, 4, 5]
result = []
for num in numbers:
    if num % 2 == 0:
        result.append(num * 2)
print(result)
# [4, 8]

# Functional Programming
numbers = [1, 2, 3, 4, 5]
result = list(
    map(
        lambda x: x * 2,
        filter(lambda x: x % 2 == 0, numbers)
    )
)
print(result)
# [4, 8]
# list(map(lambda, filter(condition, list)))
# filter compares the elements of the iterable with the condition and returns all instances or True
# Lambda is basically an anonymous function, lambda x: expression. for input x output expression.

# Core principles of Functional Programming. 
# 1. Pure Function, 2. Immutability(Once data is created, avoid modifying the original data)
# 3. First-Class Functions: Functions are first class objects, means
# functions can be assigned to variables, pass as arguments, return functions from other functions, store functions in lists or dictionaries
# 4. Higher Order functions: Accepts other function as args or returns another function
# 5. Function Composition: combining multiple functions to produce a result.
def double(x):
    return x * 2
def increment(x):
    return x + 1
result = increment(double(5))
print(result)
# 11

# Reduce function
from functools import reduce
numbers = [1, 2, 3, 4]
result = reduce(lambda x, y: x + y, numbers)
print(result)
# 10

# map and filter return iterables, reduce returns accumulated result

# Real world Example: E-Commerce
# Online store, List of product prices
# Apply 10% discount on product costing 1000 or more
from functools import reduce
prices = [500, 1000, 1500, 2000, 2500]
# Step 1: Filter products
filtered_prices = filter(
    lambda price: price >= 1000,
    prices
)
# Step 2: Apply discount
discounted_prices = map(
    lambda price: price * 0.9,
    filtered_prices
)
# Step 3: Calculate total
total = reduce(
    lambda x, y: x + y,
    discounted_prices
)
print(total)
# 6300

# Functional Programming	 |   Object-Oriented Programming
# Focuses on functions	     |   Focuses on objects
# Emphasizes immutable data	 |   Often uses mutable state
# Composes functions	     |   Combines objects and methods
# Minimizes side effects	 |   Side effects can be managed through objects
# Functions are central	     |   Classes and objects are central

# Python has both, so we combine
# It is useful for:
# Data processing pipelines. Transforming large collections of data. Writing reusable business logic. Testing and debugging.
# Concurrent programming, where minimizing shared mutable state can help.