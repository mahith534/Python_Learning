# Variables
x = 3
y = 5
z = 6
print(x+y+z)
# 14

x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)
'''
Orange
Banana
Cherry
'''

x = y = z = "Orange"
print(x)
print(y)
print(z)
'''
Orange
Orange
Orange
'''

# Arithmetic Operators
x = 15
y = 4

print(x + y)
# 19
print(x - y)
# 11
print(x * y)
# 60
print(x / y)
# 3.75
print(x % y)
# 3
print(x ** y)
# 50625
print(x // y)
# 3

# Assignment Operators
x = 10
print(x)
# 10
x += 5
print(x)
# 15
x -= 2
print(x)
# 13
x *= 3
print(x)
# 39
x /= 3
print(x)
# 13.0
x %= 7
print(x)
# 6.0
x //= 2
print(x)
# 3.0
x **= 2
print(x)
# 9.0

# Ternary Operator
num = 6
x = "Fri" if num == 5 else "Sat" if num == 6 else "Sun" if num == 7 else "weekday"
print(x)
# Sat
# For num = 5, the output will be Fri
# For num = 7, the output will be Sun

# Comparison Operators
x = 10
print(x == 10) # Returns True
print(x != 10) # Returns False
print(x < 10) # Returns False
print(x > 10) # Returns False
print(x <= 10) # Returns True
print(x >= 10) # Returns True

# Chaining Comparison Operators
x = 5
print(1 < x < 10)
# Returns True
print(1 < x and x < 10)
# Returns True

# Logical Operators
x = 5

print(x > 0 and x < 10)
# Returns True
print(x > 0 or x < 4)
# Returns True
print(not(x > 3 and x < 10))
# Returns False

# Identity Operators
x = 5
y = 10
z = 5

print(x is y)  # Returns False
print(x is z)  # Returns True
print(x is not y)  # Returns True

# is operator compares memory location of two objects, while == operator compares the values of two objects.

a = [1, 2, 3]
b = [1, 2, 3]

print(a is b)  # Returns False
print(a == b)  # Returns True

# Membership Operators
x = ["apple", "banana"]
print("banana" in x)  # Returns True
print("pineapple" not in x)  # Returns True

text = "Hello World"

print("H" in text)
# Returns True
print("hello" in text)
# Returns False
print("z" not in text)
# Returns True

# Bitwise Operators
x = 3
y = 2

print(x & y)
# Returns 2

print(x | y)
# Returns 3

print(x ^ y)
# Returns 1

print(~x)
# Returns -4
# 3 is 0000 0011 in binary, and its complement is 1111 1100, which is -4 in decimal.
x = 4
# Left Shift
print(x << 1)
# Returns 8
# 4 is 0000 0100 in binary, and shifting left by 1 bit gives 0000 1000, which is 8 in decimal. Multiply by those many 2s.

# Right Shift
print(x >> 1)

# Returns 2
# 4 is 0000 0100 in binary, and shifting right by 1 bit gives 0000 0010, which is 2 in decimal. Divide by those many 2s.

x = -8
print(x >> 1)
# Returns -4

# Unary Operators
x = 5
print(-x)
# Returns -5
y = -10
print(+y)
# Returns -10

# Operators Precedence
x = 10 + 5 * 2
print(x)
# Returns 20
# () >> Exponentiation >> +x, -x, ~x >> *, /, //, % >> +, - >> <<, >> >> & >> ^ >> | >> ==, !=, >, >=, <, <= >> =, %=, /=, //=, -=, +=, *=, **=
# for same precedence, evaluate from left to right.
