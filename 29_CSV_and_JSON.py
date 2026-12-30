# Working with CSV and JSON: two common text formats for storing data
# CSV:  rows and columns, like a spreadsheet
# JSON: nested data, looks like Python dictionaries and lists
import csv
import json
import os

# PART 1: CSV
# newline="" stops extra blank lines from appearing on Windows, without it the file will have empty lines after each row.
rows = [
    ["name", "age"],
    ["Sally", 31],
    ["Speed", 25],
]
with open("people.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerows(rows)              # writerow() writes just one row

# csv.reader gives each row as a list
with open("people.csv", newline="", encoding="utf-8") as file:
    for row in csv.reader(file):
        print(row)
# ['name', 'age']
# ['Sally', '31']
# ['Speed', '25']
# Notice: every CSV value comes back as a string, even the numbers

# csv.DictReader uses the header row as dictionary keys
with open("people.csv", newline="", encoding="utf-8") as file:
    people = list(csv.DictReader(file))
print(people[0]["name"])
# Sally

# Convert to int before doing maths
print(sum(int(person["age"]) for person in people))
# 56

# csv.DictWriter writes dictionaries
with open("scores.csv", "w", newline="", encoding="utf-8") as file:
    dict_writer = csv.DictWriter(file, fieldnames=["name", "score"])
    dict_writer.writeheader()
    dict_writer.writerow({"name": "Ada", "score": 95})

with open("scores.csv", encoding="utf-8") as file:
    print(file.read().splitlines())
# ['name,score', 'Ada,95']

# PART 2: JSON
# dumps / loads work with strings (the s stands for string)
user = {"name": "Sally", "age": 31, "active": True, "email": None}
text = json.dumps(user)
print(text)
# {"name": "Sally", "age": 31, "active": true, "email": null}
# Notice: True became true and None became null

back = json.loads(text)
print(back["age"] + 1)                  # JSON keeps numbers as numbers
# 32

# dump / load work with files. indent makes the file easy to read.
with open("user.json", "w", encoding="utf-8") as file:
    json.dump(user, file, indent=4)

with open("user.json", encoding="utf-8") as file:
    loaded = json.load(file)
print(loaded == user)
# True

# Tuples become lists, and dictionary keys always become strings
print(json.loads(json.dumps({1: (10, 20)})))
# {'1': [10, 20]}

# Invalid JSON raises JSONDecodeError
try:
    json.loads("{'name': 'Sally'}")     # JSON needs double quotes
except json.JSONDecodeError:
    print("Invalid JSON")
# Invalid JSON

# PART 3: Converting CSV to JSON
converted = [{"name": p["name"], "age": int(p["age"])} for p in people]
print(json.dumps(converted))
# [{"name": "Sally", "age": 31}, {"name": "Speed", "age": 25}]

# Clean up the files this lesson created
for filename in ("people.csv", "scores.csv", "user.json"):
    os.remove(filename)

