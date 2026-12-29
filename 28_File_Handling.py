# File Handling: reading from and writing to files on disk
# open(filename, mode) returns a file object. Common modes:
#   "r"  read (default), error if the file does not exist
#   "w"  write, creates the file or ERASES the existing content
#   "a"  append, adds to the end, creates the file if missing
#   "x"  create, error if the file already exists
#   add "b" for binary files such as images: "rb", "wb"
import os
from pathlib import Path

# PART 1: Writing
# 'with' closes the file automatically, even if an error happens inside the block.
# Always pass encoding="utf-8" so the file reads the same on every computer.
with open("sample.txt", "w", encoding="utf-8") as file:
    file.write("First line\n")          # write() does not add \n for you
    file.write("Second line\n")         # If \n isn't given, the text continues at the last line, unlike print it doesn't go to next line.

# Append: keeps the existing content
with open("sample.txt", "a", encoding="utf-8") as file:
    file.write("Third line\n")

# PART 2: Reading
# read(): the whole file as one string
with open("sample.txt", "r", encoding="utf-8") as file:
    content = file.read()
print(len(content))
# 34

# Loop over the file: one line at a time, best for big files
with open("sample.txt", encoding="utf-8") as file:
    for number, line in enumerate(file, start=1):
        print(number, line.strip())     # strip() removes the \n at the end
# 1 First line
# 2 Second line
# 3 Third line

# readlines(): a list of all lines, each still ending in \n
with open("sample.txt", encoding="utf-8") as file:
    print(file.readlines())
# ['First line\n', 'Second line\n', 'Third line\n']

# PART 3: The file position
# Reading moves a cursor forward. seek(0) moves it back to the start.
with open("sample.txt", encoding="utf-8") as file:
    print(file.readline().strip())
    print(file.readline().strip())
    file.seek(0)
    print(file.readline().strip())
# First line
# Second line
# First line

# PART 4: Handling missing files (see 12_Exception_Handling.py)
try:
    with open("missing.txt", encoding="utf-8") as file:
        print(file.read())
except FileNotFoundError:
    print("That file does not exist")
# That file does not exist

# PART 5: pathlib, the modern way to work with paths
path = Path("sample.txt")
print(path.exists())
# True
print(path.name, path.stem, path.suffix)
# sample.txt sample .txt

# Short files can be read or written in one call, no open() needed
print(path.read_text(encoding="utf-8").splitlines()[0])
# First line

# Join paths with / instead of typing slashes inside strings
print((Path("data") / "2026" / "report.txt").parts)
# ('data', '2026', 'report.txt')

# PART 6: Deleting
os.remove("sample.txt")                 # same as path.unlink()
print(path.exists())
# False

