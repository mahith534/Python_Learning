# Strings

print("Hi")
# Hi
print("He is called 'Johnny'")
# He is called 'Johnny'
print('He is called "Johnny"')
# He is called "Johnny"

# Multi-line Strings
a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt ut labore et dolore magna aliqua."""
print(a)
# Lorem ipsum dolor sit amet,
# consectetur adipiscing elit,
# sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.


a = '''Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua.'''
print(a)
# Lorem ipsum dolor sit amet,
# consectetur adipiscing elit,
# sed do eiusmod tempor incididunt
# ut labore et dolore magna aliqua.

# String Index
a = "Hello, World!"
print(a[1])
# e

# String Length
a = "Hello, World!"
print(len(a))
# 13

# String Slicing
b = "Hello, World!"
print(b[2:5])
# llo
print(b[:5])
# Hello
print(b[2:])
# llo, World!
print(b[-5:-2])
# orld

# String Methods
print(b.upper())
# HELLO, WORLD!
print(b.lower())
# hello, world
print(b.strip())
# Hello, World!
print(b.replace("H", "J"))
# Jello, World!
print(b.split(","))

# String concatenation
a = "Hello"
b = "World"
c = a + b
print(c)
# HelloWorld
d = a + " " + b
print(d)
# Hello World

# Format Strings
age = 22
txt = f"My name is Mahith, I am {age:.2f}"
print(txt)

# Escape Characters
txt = "We \tare \nthe \rso-\bcalled \"Vikings\" \\from the north."
print(txt)
# \r rewrites the part of the string after it, so the output will be:
# We 	are
# socalled "Vikings" \from the north.

print("\f") # Form feed, to tell printers to go to next page.(Old printers)
# Octal Value
print("\110") # H

print("\x48") # Hexadecimal Value
# H

# More String Methods 
text = "hello world"
print("capitalize():", text.capitalize())
# Returns 'Hello world'
print("casefold():", "HELLO".casefold())
# Returns 'hello'
print("center():", text.center(20, "-"))
# Returns '----hello world-----'
print("count():", text.count("l"))
# Returns 3
print("encode():", text.encode())
# Returns b'hello world'
print("endswith():", text.endswith("world"))
# Returns True
text5 = "Hello\tWorld"
print(text5)
# Returns 'Hello	World'
print("expandtabs():", text5.expandtabs(10))
# Returns 'Hello		World'
print("find():", text.find("world"))
# Returns 6 # -1 if not found
print("format():", "My age is {}".format(22))
# Returns 'My age is 22.00'
print("format_map():", "{x} + {y}".format_map({"x": 10, "y": 20}))
# Returns '10 + 20'
print("index():", text.index("world"))
# Returns 6 # ValueError if not found
print("isalnum():", "Hello123".isalnum())
# Returns True
print("isalpha():", "Hello".isalpha())
# Returns True
print("isascii():", "Hello".isascii())
# Returns True
print("isdecimal():", "123".isdecimal())
# Returns True
print("isdigit():", "123".isdigit())
# Returns True
print("isidentifier():", "variable1".isidentifier())
# Returns True
print("islower():", text.islower())
# Returns True
print("isnumeric():", "123".isnumeric())
# Returns True
print("isprintable():", "Hello\nWorld".isprintable())
# Returns False
print("Hello\nWorld")
# Returns:
# Hello
# World
print("isspace():", "   ".isspace())
# Returns True
print("istitle():", "Hello World".istitle())
# Returns True, Checks if first letter of each word is capitalized.
text2 = "HELLO"
print("isupper():", text2.isupper())
# Returns True
print("join():", "-".join(["a", "b", "c"]))
# Returns 'a-b-c'
print("ljust():", text.ljust(20, "*"))
# Returns 'hello world*********', Justifies with left padding with *
print("lower():", text2.lower())
# Returns 'hello'
text4 = "   spaced text   "
print("lstrip():", text4.lstrip())
# Returns 'spaced text   '
print("maketrans():", "hello".maketrans("h", "H"))
# Returns {104: 72}, 104 is the ASCII value of 'h' and 72 is the ASCII value of 'H', for translate()
print("translate():", "hello".translate("hello".maketrans("h", "H")))
# Returns 'Hello'
print("partition():", text.partition(" "))
# Returns ('hello', ' ', 'world')
print("replace():", text.replace("world", "Python"))
# Returns 'hello Python'

text11 = "HelloHelloHello"
print("rfind():", text11.rfind("Hello"))
# Returns 10, rightmost index of the substring, -1 if not found
print("rindex():", text11.rindex("Hello"))
# Returns 10, rightmost index of the substring, ValueError if not found
print("rjust():", text.rjust(20, "*"))
# Returns '*********hello world', Justifies with right padding with *
print("rpartition():", "Hi I am Mahith".rpartition(" "))
# Returns ('Hi I am', ' ', 'Mahith')
text6 = "apple,banana,orange"
print("rsplit():", text6.rsplit(","))
# Returns ['apple', 'banana', 'orange']
print("rstrip():", text4.rstrip())
# Returns '   spaced text'
print("split():", text6.split(","))
# Returns ['apple', 'banana', 'orange']
filename = "archive.backup.tar.gz"

# Separates the final extension cleanly
name, ext = filename.rsplit(".", 1)
print(name)  # 'archive.backup.tar'
print(ext)   # 'gz'

text7 = "Hello\nWorld\nPython"
print("splitlines():", text7.splitlines())
# Returns ['Hello', 'World', 'Python']
print("startswith():", text.startswith("hello"))
# Returns True
print("strip():", text4.strip())
# Returns 'spaced text'
print("swapcase():", "Hello World".swapcase())
# Returns 'hELLO wORLD'
print("title():", text.title())
# Returns 'Hello World'
print("upper():", text.upper())
# Returns 'HELLO WORLD'
text3 = "123"
print("zfill():", text3.zfill(5))
# Returns '00123', Pads with zeros on the left, to fill the width.