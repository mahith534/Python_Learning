# Exception Handling
# try lets you test code for errors
# except lets you handle the error.
# else block lets you execute code when there is no error.
# finally block lets you execute code, regardless of the result of the try- and except blocks.
try:
  print(x)
except NameError:
  print("Variable x is not defined")
except:
  print("Something else went wrong")
# Variable x is not defined

# No error
try:
  print("Hello")
except:
  print("Something went wrong")
else:
  print("Nothing went wrong")
# Hello
# Nothing went wrong

# Finally
try:
  print(x)
except:
  print("Something went wrong")
finally:
  print("The 'try except' is finished")
# Something went wrong
# The 'try except' is finished

# Raise an Exception
x = -1
# if x < 0:
#   raise Exception("Sorry, no numbers below zero")

# Raise Type Error 
x = "hello"

# if not type(x) is int:
#   raise TypeError("Only integers are allowed")

