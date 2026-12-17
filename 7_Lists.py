# Lists
thislist = ["apple", "banana", "cherry", "apple", "cherry"]
print(thislist)
# ['apple', 'banana', 'cherry', 'apple', 'cherry']
print(len(thislist))
# 5
list1 = ["abc", 34, True, 40, "male"]
print(type(list1))
# <class 'list'>
mylist = list(("apple", "banana", "cherry")) # note the double round-brackets
print(mylist)
# ['apple', 'banana', 'cherry']
print(mylist[1])
# banana
print(mylist[-1])
# cherry
print(mylist[2:5])
# ['cherry']
print(mylist[-4:-1])
# ['apple', 'banana', 'cherry']

if "apple" in mylist:
  print("Yes, 'apple' is in the fruits list")
# Yes, 'apple' is in the fruits list

mylist[1] = "pear"
print(mylist)
# ['apple', 'pear', 'cherry']

mylist[1:2] = ["blackcurrant", "watermelon"]
print(mylist)
# ['apple', 'blackcurrant', 'watermelon']

print(mylist[1:2])
# ['blackcurrant']

thislist = ["apple", "banana", "cherry"]
thislist[1:3] = ["watermelon"]
print(thislist)
# ['apple', 'watermelon']

# List methods
thislist = ["apple", "banana", "cherry"]
thislist.insert(2, "watermelon")
print(thislist)
# ['apple', 'banana', 'watermelon', 'cherry']

thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
print(thislist)
# ['apple', 'banana', 'cherry', 'orange']

thislist = ["apple", "banana", "cherry"]
thislist.insert(1, "orange")
print(thislist)
# ['apple', 'orange', 'banana', 'cherry']

thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)
# ['apple', 'banana', 'cherry', 'mango', 'pineapple', 'papaya']

thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange")
thislist.extend(thistuple)
print(thislist)
# ['apple', 'banana', 'cherry', 'kiwi', 'orange']

thislist = ["apple", "banana", "cherry", "banana", "kiwi"]
thislist.remove("banana")
print(thislist)
# ['apple', 'cherry', 'banana', 'kiwi']

thislist = ["apple", "banana", "cherry"]
thislist.pop(1)
print(thislist)
# ['apple', 'cherry']

thislist = ["apple", "banana", "cherry"]
thislist.pop()
print(thislist)
# ['apple', 'banana']

thislist = ["apple", "banana", "cherry"]
del thislist[0]
print(thislist)
# ['banana', 'cherry']
del thislist
try:
  print(thislist)
except NameError:
  print("thislist is not defined")
# thislist is not defined

thislist = ["apple", "banana", "cherry"]
thislist.clear()
print(thislist)
# []

# Iterate through List
thislist = ["apple", "banana", "cherry"]
for x in thislist:
  print(x)
# apple
# banana
# cherry

# Iterate with index
thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])
# apple
# banana
# cherry

# Iterate with While
thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1
# apple
# banana
# cherry

# Iterate with List Comprehension
thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]
# apple
# banana
# cherry

fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = [x for x in fruits if "a" in x]
print(newlist)
# ['apple', 'banana', 'mango']

# List Sort
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
print(thislist)
# ['banana', 'kiwi', 'mango', 'orange', 'pineapple']

# Reverse Sort
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse = True)
print(thislist)
# ['pineapple', 'orange', 'mango', 'kiwi', 'banana']

# Custom sort with Key
def myfunc(n):
  return abs(n - 50)

thislist = [100, 50, 65, 82, 23]
thislist.sort(key = myfunc)
print(thislist)
# [50, 65, 23, 82, 100]

# Sort is Case sensitive
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort()
print(thislist)
# ['Kiwi', 'Orange', 'banana', 'cherry']

# Sort for Case insensitive
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key = str.lower)
print(thislist)
# ['banana', 'cherry', 'Kiwi', 'Orange']

# Reverse
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.reverse()
print(thislist)
# ['cherry', 'Kiwi', 'Orange', 'banana']

# Copy
thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
print(mylist)
# ['apple', 'banana', 'cherry']

# If we use assignment operator to copy a list, any changes made to the new list will also be made to the original list.
thislist = ["apple", "banana", "cherry"]
mylist = thislist
mylist[0] = "kiwi"
print(thislist)
# ['kiwi', 'banana', 'cherry']

# Copy with List method
thislist = ["apple", "banana", "cherry"]
mylist = list(thislist)
print(mylist)
# ['apple', 'banana', 'cherry']

# Copy with :(Slice operator)
thislist = ["apple", "banana", "cherry"]
mylist = thislist[:]
print(mylist)
# ['apple', 'banana', 'cherry']

# Join
list1 = ["a", "b", "c"]
list2 = [1, 2, 3]
list3 = list1 + list2
print(list3)
# ['a', 'b', 'c', 1, 2, 3]

# Append
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]
for x in list2:
  list1.append(x)
print(list1)
# ['a', 'b', 'c', 1, 2, 3]

list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]
list1.append(list2)
print(list1)
# ['a', 'b', 'c', [1, 2, 3]]

# Extend
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]
list1.extend(list2)
print(list1)
# ['a', 'b', 'c', 1, 2, 3]

# Count
list1 = ["a", "b" , "c", "a", "b"]
print(list1.count("a"))
# 2

# Index
list1 = ["a", "b" , "c", "a", "b"]
print(list1.index("a"))
# 0

# Slice index includes the left one, not the right one.
list1 = [0,1,2,3,4,5,6,7,8,9,10]
print(list1[2:6])

# Multiply Lists
list2 = [0]*9
print(list2)

# List can have multiple datatypes in it
list3 = [False, 0 , 1, "Hi", [1,2,3], {"Hi", "I"}, (1,2)]
print(list3)