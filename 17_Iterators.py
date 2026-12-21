# Iterator is an object that you can traverse through all the values, consists of the methods __iter__() and __next__().
# Strings, Lists, tuples, dictionaries, and sets are all iterable objects. They are iterable containers which you can get an iterator from.

mytuple = ("apple", "banana", "cherry")
myit = iter(mytuple)
print(next(myit))
print(next(myit))
print(next(myit))
# apple
# banana
# cherry

# Using for loop, The for loop actually creates an iterator object and executes the next() method for each loop.
mytuple = ("apple", "banana", "cherry")
for x in mytuple:
  print(x)
# apple
# banana
# cherry

# To create an object/class as an iterator you have to implement the methods __iter__() and __next__() to your object.
# The __iter__() method acts similar, you can do operations (initializing etc.), but must always return the iterator object itself.
# The __next__() method also allows you to do operations, and must return the next item in the sequence.
class MyNumbers:
  def __iter__(self):
    self.a = 1
    return self
  def __next__(self):
    x = self.a
    self.a += 1
    return x
myclass = MyNumbers()
myiter = iter(myclass)
print(next(myiter))
print(next(myiter))
print(next(myiter))
# 1
# 2
# 3

# Stop Iteration
class MyNumbers:
  def __iter__(self):
    self.a = 1
    return self
  def __next__(self):
    if self.a <= 5:
      x = self.a
      self.a += 1
      return x
    else:
      raise StopIteration
myclass = MyNumbers()
myiter = iter(myclass)
for x in myiter:
  print(x)
# 1
# 2
# 3
# 4
# 5

# Enumerate
x = ('apple', 'banana', 'cherry')
for y, z in enumerate(x):
  print(y, z)
# 0 apple
# 1 banana
# 2 cherry

# Custom Starting
for index, fruit in enumerate(x, start=2):
    print(index, fruit)
# 1 apple
# 2 banana
# 3 cherry

# Enumerate to List
fruits = ["Apple", "Banana", "Mango"]
result = list(enumerate(fruits))
print(result)
# [(0, 'Apple'), (1, 'Banana'), (2, 'Mango')]

# Prefer enumerate() when you need index and a value while iterating.
