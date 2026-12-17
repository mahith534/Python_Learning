# A set is a collection which is unordered, unchangeable*, and unindexed. Items can be removed and added, Duplicates not allowed.
thisset = {"apple", "banana", "cherry"}
print(thisset)
# {'apple', 'cherry', 'banana'}

thisset = {"apple", "banana", "cherry", True, 1, 2, False, 0} # Set can have multiple datatypes
print(thisset)
# {False, True, 2, 'banana', 'cherry', 'apple'}, True and 1, and False and 0 are considered the same

print(len(thisset))
# 6

thisset = set(("apple", "banana", "cherry")) # note the double round-brackets
print(thisset)
print(type(thisset))
# <class 'set'>

print("banana" in thisset)
# True

# Add items
thisset = {"apple", "banana", "cherry"}
thisset.add("orange")
print(thisset)
# {'banana', 'apple', 'cherry', 'orange'}

# Add iterable
thisset = {"apple", "banana", "cherry"}
tropical = {"pineapple", "mango", "papaya"}
thisset.update(tropical)
print(thisset)
# {'mango', 'papaya', 'apple', 'cherry', 'banana', 'pineapple'}

# Add any iterable
thisset = {"apple", "banana", "cherry"}
mylist = ["kiwi", "orange"]
thisset.update(mylist)
print(thisset)
# {'kiwi', 'banana', 'apple', 'cherry', 'orange'}

# Remove
thisset.remove("banana")
print(thisset)
# {'cherry', 'orange', 'apple', 'kiwi'}

# Discard
thisset.discard("banana") # Will remove the item if exists else does NOT raise an error
print(thisset)
# {'cherry', 'orange', 'apple', 'kiwi'} 

# Pop will remove a random item.
x = thisset.pop()
print(x)
print(thisset)
# Once it was kiwi, Once apple, and once cherry

# Clear
thisset.clear()
print(thisset)
# set()

# Delete
del thisset
try:
    print(thisset)
except NameError:
    print("deleted, so doesn't exist")
# deleted, so doesn't exist

# Iterate
thisset = {"apple", "banana", "cherry"}
for x in thisset:
  print(x) # As sets are unordered. The output order is also random
# apple
# banana
# cherry

# Join with Union, Can be used for multiple sets, or even multiple iterables
set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set3 = set1.union(set2)
print(set3)
# {1, 'b', 'a', 'c', 2, 3}

x = {"a", "b", "c"}
y = (1, 2, 3)

z = x.union(y)
print(z)
# {1, 2, 3, 'a', 'b', 'c'}

set1 = {"a", "b", "c"}
set2 = {1, 2, 3}

set3 = set1 | set2 # Can be used for multiple sets as well
print(set3)
# {'b', 1, 2, 3, 'a', 'c'}

# The update() changes the original set, and does not return a new set.
set1 = {"a", "b" , "c"}
set2 = {1, 2, 3}
set1.update(set2)
print(set1)
# {1, 2, 'b', 3, 'a', 'c'}

# Intersection
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.intersection(set2) # Keep only dupes 
set3 = set1 & set2 # Same thing
print(set3)
# {'apple'}

# Intersection_Update
set1.intersection_update(set2)
print(set1)
# {'apple'}

# Test Intersection with bool
set1 = {"apple", 1,  "banana", 0, "cherry"}
set2 = {False, "google", 1, "apple", 2, True}
set3 = set1.intersection(set2)
print(set3)
# {False, 1, 'apple'}

# Difference
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.difference(set2)
set3 = set1 - set2 # Same thing
print(set3)
# {'banana', 'cherry'}

# Difference Update
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set1.difference_update(set2)
print(set1)
# {'cherry', 'banana'}

# Symmetric Difference
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set3 = set1.symmetric_difference(set2)
set3 = set1 ^ set2 # Same thing
print(set3)
# {'google', 'microsoft', 'cherry', 'banana'}

# Symmetric Difference Update
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}
set1.symmetric_difference_update(set2)
print(set1)
# {'microsoft', 'banana', 'cherry', 'google'}

# Frozenset is immutable version of a set.
x = frozenset({"apple", "banana", "cherry"})
print(x)
# frozenset({'cherry', 'banana', 'apple'})
print(type(x))
# <class 'frozenset'>

fs = frozenset({1, 2, 3})
cp = fs.copy()
print(fs)
print(cp)
# frozenset({1, 2, 3})
# frozenset({1, 2, 3})

a = frozenset({1, 2})
b = frozenset({3, 4})
c = frozenset({2, 3})
print(a.isdisjoint(b))
print(a.isdisjoint(c))
# True
# False

a = frozenset({1, 2})
b = frozenset({1, 2, 3})
print(a.issubset(b))
print(a <= b)
print(a < b)
# False
# True
# True
# True

a = frozenset({1, 2, 3})
b = frozenset({1, 2})
print(a.issuperset(b))
print(a >= b)
print(a > b)
# True
# True
# True

