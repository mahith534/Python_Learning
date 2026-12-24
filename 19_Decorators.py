# Function Wrappers
def greet():
    print("Hello!")

def wrapper(func):
    print("Before function execution")
    func()
    print("After function execution")

wrapper(greet)
# Before function execution
# Hello!
# After function execution
# A decorator is a function that takes another function as input and returns a new function.
# Define the decorator first, then apply it with @decorator_name above the function.
# changecase function takes func as input and returns a func as output
def changecase(func):
  def myinner(x):
    return func(x).upper()
  return myinner

@changecase
def myfunction(nam):
  return "Hello " + nam

@changecase
def otherfunction(nam):
  return "I am " + nam + "!"

print(myfunction("Sally"))
# HELLO SALLY
print(otherfunction("Speed"))
# I AM SPEED

def changecase2(func):
  def myinner2(*args, **kwargs):
    return func(*args, **kwargs).upper()
  return myinner2

@changecase2
def myfunction2(nam, nam2):
  return "Hello " + nam + nam2
print(myfunction2("John", "Wick"))
# HELLO JOHNWICK

# Decorators with Arguments
def changecase(n):
  def changecase(func):
    def myinner():
      if n == 1:
        a = func().lower()
      else:
        a = func().upper()
      return a
    return myinner
  return changecase

@changecase(1)
def myfunction():
  return "Hello Linus"
print(myfunction())
# hello linus

# Multiple Decorators
def changecase(func):
  def myinner():
    return func().upper()
  return myinner

def addgreeting(func):
  def myinner():
    return "Hello " + func() + " Have a good day!"
  return myinner

@addgreeting
@changecase
def myfunction():
  return "Tobias"
print(myfunction())
# Hello TOBIAS Have a good day!
# First changecase happens on tobias and then addgreeting happens

# Funciton Metadata
def myfunction():
  return "Have a great day!"

print(myfunction.__name__)
# myfunction

# decorated function loses metadata
def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Have a great day!"

print(myfunction.__name__)
# myinner

# To Preserve the original name and docstring we use functools
import functools

def changecase(func):
  @functools.wraps(func)
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Have a great day!"

print(myfunction.__name__)
# myfunction