# Since 3.7, dictionaries are ordered. In Python 3.7 and later, dictionaries maintain the insertion order of items. This means that when you iterate over a dictionary, the items will be returned in the order they were added.
# For versions 3.6 and earlier, dictionaries do not maintain any order of items.
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
print(thisdict)
# {'brand': 'Ford', 'model': 'Mustang', 'year': 1964}

#Duplicate values will overwrite existing values:
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964,
  "year": 2020
}
print(thisdict)
# {'brand': 'Ford', 'model': 'Mustang', 'year': 2020}

print(len(thisdict))
# 3

thisdict = {
  "brand": "Ford",
  "electric": False,
  "year": 1964,
  "colors": ["red", "white", "blue"]
}
print(thisdict)
# {'brand': 'Ford', 'electric': False, 'year': 1964, 'colors': ['red', 'white', 'blue']}

print(type(thisdict))
# <class 'dict'>

thisdict = dict(name = "John", age = 36, country = "Norway")
print(thisdict)
# {'name': 'John', 'age': 36, 'country': 'Norway'}

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
x = thisdict["model"]
y = thisdict.get("model")
z = thisdict.keys()
print(x,y,z)
# Mustang
# Mustang
# dict_keys(['brand', 'model', 'year'])
print(type(z))
# <class 'dict_keys'>

car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}
x = car.keys()
print(x) #before the change
# dict_keys(['brand', 'model', 'year'])
car["color"] = "white"
print(x) #after the change
# dict_keys(['brand', 'model', 'year', 'color'])

x = thisdict.values()
print(x)
# dict_values(['Ford', 'Mustang', 1964])

car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}
x = car.values()
print(x) #before the change
# dict_values(['Ford', 'Mustang', 1964])
car["year"] = 2026
print(x) #after the change
# dict_values(['Ford', 'Mustang', 2026])

car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}
x = car.values()
print(x) #before the change
# dict_values(['Ford', 'Mustang', 1964])
car["color"] = "red"
print(x) #after the change
# dict_values(['Ford', 'Mustang', 1964, 'red'])

x = car.items()
print(x)
# dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964), ('color', 'red')])

car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}
x = car.items()
print(x) #before the change
# dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964)])
car["year"] = 2020
print(x) #after the change
# dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 2020)])

car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}
x = car.items()
print(x) #before the change
# dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964)])
car["color"] = "red"
print(x) #after the change
# dict_items([('brand', 'Ford'), ('model', 'Mustang'), ('year', 1964), ('color', 'red')])

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
if "model" in thisdict:
  print("Yes, 'model' is in thisdict")
# Yes, 'model' is in thisdict
if "Mustang" in thisdict:
  print("Yes, 'Mustang' is in thisdict")
# As Mustang is a value, not a key, it can't be accessed.

thisdict.update({"year": 2020})
print(thisdict)
# {'brand': 'Ford', 'model': 'Mustang', 'year': 2020}

thisdict.update({"color": "red"})
print(thisdict)
# {'brand': 'Ford', 'model': 'Mustang', 'year': 2020, 'color': 'red'}

thisdict.pop("model")
print(thisdict)
# {'brand': 'Ford', 'year': 2020, 'color': 'red'}

# popitem() removes the lat inserted item
thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.popitem()
print(thisdict)
# {'brand': 'Ford', 'model': 'Mustang'}

del thisdict["model"]
print(thisdict)
# {'brand': 'Ford'}

del thisdict
try:
  print(thisdict)
except NameError:
  print("Deleted thisdict, so doesnt exist")
# Deleted thisdict, so doesn't exist

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
thisdict.clear()
print(thisdict)
# {}

thisdict = {
  "brand": "Ford",
  "model": "Mustang",
  "year": 1964
}
for x in thisdict:
  print(x)
# brand
# model
# year

for x in thisdict:
  print(thisdict[x])
# Ford
# Mustang
# 1964

for x in thisdict.values():# Similarly keys, items can also be used.
  print(x)
# Ford
# Mustang
# 1964

