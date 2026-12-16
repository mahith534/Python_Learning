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
