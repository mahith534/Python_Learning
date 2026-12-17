# Functions
def my_function():
  print("Hello from a function")
my_function()
# Hello from a function
def get_greeting():
  return "Hello from a function"

message = get_greeting()
print(message)
# Hello from a function
print(get_greeting())
# Hello from a function
# To develop later, we put pass keyword. It basically means move on.

# Arguments / Parameters
def my_function(fname):
  print(fname + " Doe")

my_function("Emil")
my_function("Tobias")
my_function("Linus")
# Emil Doe
# Tobias Doe
# Linus Doe

# The terms parameter and argument: information that are passed into a function.
# From a function's perspective:
# A parameter is the variable listed inside the parentheses in the function definition. Ex: fname
# An argument is the actual value that is sent to the function when it is called. Ex: "Emil"

# Default Parameter Values
def my_function(name = "friend"):
  print("Hello", name)
my_function()
my_function("Linus")
# Hello friend
# Hello Linus

# Keyword Arguments, sending arguments with key = value, Order doesn't matter
def my_function(animal, name):
  print("I have a", animal)
  print("My", animal + "'s name is", name)
my_function(animal = "dog", name = "Buddy")
# I have a dog
# My dog's name is Buddy

# Positional Arguments, Order matters
def my_function(animal, name):
  print("I have a", animal)
  print("My", animal + "'s name is", name)
my_function("dog", "Buddy")
# I have a dog
# My dog's name is Buddy

# You can mix positional and keyword arguments in a function call. However, positional arguments must come before keyword arguments
def my_function(animal, name, age):
  print("I have a", age, "year old", animal, "named", name)

my_function("dog", name = "Buddy", age = 5)
# I have a 5 year old dog named Buddy

# Any datatype can be sent as args, list example
def my_function(fruits):
  for fruit in fruits:
    print(fruit)

my_fruits = ["apple", "banana", "cherry"]
my_function(my_fruits)
# apple
# banana
# cherry

# Return values
def my_function(x, y):
  return x + y

result = my_function(5, 3)
print(result)
# 8

# Function returning list
def my_function():
  return ["apple", "banana", "cherry"]

fruits = my_function()
print(fruits[0])
# apple

# Force Position only args
def my_function(name, /):
  print("Hello", name)
my_function("Emil")
# Hello Emil

# Keyword-Only Arguments
def my_function(*, name):
  print("Hello", name)
my_function(name = "Emil")
# Hello Emil

# Combining Positional and Keyword Only
def my_function(a, b, /, *, c, d):
  return a + b + c + d
result = my_function(5, 10, c = 15, d = 20)
print(result)
# 50

