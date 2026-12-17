# Conditional Statements
a = 200
b = 33
if b > a:
  print("b is greater than a")
elif a == b:
  print("a and b are equal")
else:
  print("a is greater than b")
# a is greater than b

# Shorthand If
a = 2
b = 330
print("A") if a > b else print("B")
# B

# Logical Operators
a = 200
b = 33
c = 500
if a > b and a > c:
    print("Both conditions are True")
# No output because a > c is False

if a > b or a > c:
    pass # basically as a placeholder, does nothing. For example, if you want to implement a function later, but not now, you can use pass statement to avoid getting an error.
    print("At least one of the conditions is True")

if not a > b:
    print("a is NOT greater than b")
# At least one of the conditions is True

# Match Statement
x = 2
match x:
    case 1:
        print("One")
    case 2:
        print("Two")
    case 3:
        print("Three")
    case _:
        print("Something else")
# Two
