# Tuples: Ordered, Unchangeable, Allow duplicates
thistuple = ("apple", "banana", "cherry")
print(thistuple)
# ('apple', 'banana', 'cherry')
thistuple = "apple", "banana", "cherry"
print(thistuple)
# ('apple', 'banana', 'cherry')

print(len(thistuple))
# 3

thistuple = ("apple",)
print(type(thistuple))
# <class 'tuple'>

#NOT a tuple
thistuple = ("apple")
print(type(thistuple))
# <class 'str'>

thistuple = ()
print(type(thistuple))
# <class 'tuple'>

tuple1 = ("abc", 34, True, 40, "male")
thistuple = tuple({"apple", "banana", "cherry"}) # note the double round-brackets, make it list or set it will become tuple, for set it will lose the order
print(thistuple)

thistuple = ("apple", "banana", "cherry")
print(thistuple[1])
# banana

thistuple = ("apple", "banana", "cherry")
print(thistuple[-1])
# cherry

print(thistuple[0:2])
# ('banana', 'cherry')

thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[:4])
# ('apple', 'banana', 'cherry', 'orange')

print(thistuple[2:])
# ('cherry', 'orange', 'kiwi', 'melon', 'mango')

thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[-4:-1])
# ('orange', 'kiwi', 'melon')

if "apple" in thistuple:
  print("Yes")
# Yes

# Change values, convert to list and then change
x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)
print(x)
# ('apple', 'kiwi', 'cherry')
# Add element, Remove element, 

# tuples can be concatenated
thistuple = ("apple", "banana", "cherry")
y = ("orange",)
thistuple += y
print(thistuple)
# ('apple', 'banana', 'cherry', 'orange')

del thistuple
try:
  print(thistuple)
except NameError:
  print("NameError, As thistuple was deleted")
# NameError, As thistuple was deleted

# Unpacking
fruits = ("apple", "banana", "cherry")
(green, yellow, red) = fruits
print(green)
print(yellow)
print(red)
# apple
# banana
# cherry

fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
(green, yellow, *red) = fruits
print(green)
print(yellow)
print(red)
# apple
# banana
# ['cherry', 'strawberry', 'raspberry']

fruits = ("apple", "mango", "papaya", "pineapple", "cherry")
(green, *tropic, red) = fruits
print(green)
print(tropic)
print(red)
# apple
# ['mango', 'papaya', 'pineapple']
# cherry

thistuple = ("apple", "banana", "cherry")
for x in thistuple:
  print(x)
# apple
# banana
# cherry

thistuple = ("apple", "banana", "cherry")
for i in range(len(thistuple)):
  print(thistuple[i])
# apple
# banana
# cherry

thistuple = ("apple", "banana", "cherry")
i = 0
while i < len(thistuple):
  print(thistuple[i])
  i = i + 1
# apple
# banana
# cherry

tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)

tuple3 = tuple1 + tuple2
print(tuple3)
# ('a', 'b', 'c', 1, 2, 3)

fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2

print(mytuple)
# ('apple', 'banana', 'cherry', 'apple', 'banana', 'cherry')

print(mytuple.count('apple'))
# 2

print(mytuple.index('banana'))
# 1