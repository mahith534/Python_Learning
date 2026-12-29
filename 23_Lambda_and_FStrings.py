# Lambda and F-Strings

# PART 1: Lambda (a small anonymous function, see 15_Lambda.py)
# Syntax: lambda arguments: expression
double = lambda x: x * 2
print(double(5))
# 10

# Common use: sorting by a custom key
people = [("Sally", 31), ("Speed", 25), ("Ada", 36)]
by_age = sorted(people, key=lambda person: person[1])
print(by_age)
# [('Speed', 25), ('Sally', 31), ('Ada', 36)]

# PART 2: F-Strings (formatted string literals, Python 3.6+)
# Put an f before the quotes and write expressions inside { }
name = "Sally"
age = 31
print(f"My name is {name} and I am {age} years old.")
# My name is Sally and I am 31 years old.

# Expressions work inside the braces
print(f"Next year I will be {age + 1}.")
# Next year I will be 32.

# Number formatting: :.2f means 2 decimal places
price = 3.14159
print(f"Price: {price:.2f}")
# Price: 3.14

# Thousands separator
population = 1234567
print(f"Population: {population:,}")
# Population: 1,234,567

# Width and alignment: :<10 left, :>10 right, :^10 centered
print(f"[{'left':<10}]")
# [left      ]
print(f"[{'left':<12}]")
# [left        ]
print(f"[{'right':>10}]")
# [     right]
print(f"[{'mid':^10}]")
# [   mid    ]

# Padding numbers with zeros
print(f"Order number: {42:05d}")
# Order number: 00042

# Conversion flags: !r uses repr(), !s uses str()
print(f"{'hi'!r}")
# 'hi'

# Self-documenting expressions (Python 3.8+): shows the expression and its value
width = 4
print(f"{width * 2}")
# 8
print(f"{width * 2=}")
# width * 2=8

# Lambda and f-string together
show = lambda label, value: f"{label:>8}: {value:.1f}"
print(show("Score", 9.25))
#    Score: 9.2
