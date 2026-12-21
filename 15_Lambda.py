# Lambda
x = lambda a : a + 10
print(x(5))
# 15

#Lambda can take multiple arguments
x = lambda a, b : a * b
print(x(5, 6))
# 30

# function that always doubles the number
def myfunc(n):
  return lambda a : a * n
mydoubler = myfunc(2)
print(mydoubler(11))
# 22

# Lambda with map
# map(function, iterable), applies the function to every element in the iterable
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))
print(doubled)
# [2, 4, 6, 8, 10]
print(type(map(lambda x: x * 2, numbers)))
# <class 'map'>

# Lambda with filter()
numbers = [1, 2, 3, 4, 5, 6, 7, 8]
odd_numbers = list(filter(lambda x: x % 2 != 0, numbers))
print(odd_numbers)
# [1, 3, 5, 7]

# Lambda with sorted()
students = [("Emil", 25), ("Tobias", 22), ("Linus", 28)]
sorted_students = sorted(students, key=lambda x: x[1])
print(sorted_students)
# [('Tobias', 22), ('Emil', 25), ('Linus', 28)]

# Sort by Length of string
words = ["apple", "pie", "banana", "cherry"]
sorted_words = sorted(words, key=lambda x: len(x))
print(sorted_words)
# ['pie', 'apple', 'banana', 'cherry']

# Lambda with reduce
from functools import reduce
payments = [1000, 2000, 3000, 4000]
total = reduce(
    lambda x, y: x + y,
    payments
)
print(total)
# 1000 + 2000 = 3000
# 3000 + 3000 = 6000
# 6000 + 4000 = 10000
# 10000

