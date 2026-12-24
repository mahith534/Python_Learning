# RegEx: sequence of characters that forms a search pattern. Can be used to check if a string contains the specified search pattern.
import re
# Function	    Description
# findall	    Returns a list containing all matches
# search	    Returns a Match object if there is a match anywhere in the string
# split	        Returns a list where the string has been split at each match
# sub	        Replaces one or many matches with a string

# re.match()
# Checks whether a pattern matches at the beginning of a string.
text = "Python is awesome. Python is human readable"
result = re.match("Python", text)
print(result)
# <re.Match object; span=(0, 6), match='Python'> The index for Python starts at 0 and ends at 6
print(result.group())
# Python
print(result.span())
# (0, 6)
print(result.string)
# returns the string passed into the function.
print(type(result))
# <class 're.Match'>
# if text isn't found at the start of the string, returns None
print(re.match("awesome", text))
# None

# re.search()
# Searches for the first occurrence of a pattern anywhere in the string.
text = "I love Python programming"
result = re.search("Python", text)
print(result.group())
# Python
print(result.start())
# 7
print(result)
# <re.Match object; span=(7, 13), match='Python'>
print(type(result))
# <class 're.Match'>
res2 = re.search("Java", text)
print(res2)
# None # If we try group() or start() on fail case it will return AttributeError: NoneType obj has no attribute 'start'/'group'

# re.findall()
# Returns a list containing all non-overlapping matches.
text = "I have 10 apples and 20 oranges"
result = re.findall(r"\d+", text)
print(result)
# ['10', '20']

# re.fullmatch()
# Returns a Match only if the WHOLE string matches the pattern.
print(re.fullmatch(r"\d+", "12345"))
# <re.Match object; span=(0, 5), match='12345'>
print(re.fullmatch(r"\d+", "123abc"))
# None

# re.finditer()
# Like findall, but returns an iterator of Match objects (gives you positions too).
text = "cat bat rat"
for m in re.finditer(r"[cb]at", text):
    print(m.group(), m.span())
# cat (0, 3)
# bat (4, 7)

# re.sub()
# Replaces every match with a string (or with the result of a function).
print(re.sub(r"\d", "#", "call 555-1234"))
# call ###-####
print(re.sub(r"\d+", "N", "a1 b22 c333", count=1))
# 1, aN b22 c333 # 2, aN bN c333 # 3, aN bN cN
# A function receives each Match object and returns the replacement text
print(re.sub(r"\d+", lambda m: str(int(m.group()) * 2), "a1 b22"))
# a2 b44

# re.subn()
# Same as sub, but returns a tuple: (new_string, number_of_replacements)
print(re.subn(r"o", "0", "foo boo"))
# ('f00 b00', 4)

# re.split()
# Splits the string at every match. maxsplit limits how many splits happen.
print(re.split(r"[,;]\s*", "apple, pear;kiwi"))
# ['apple', 'pear', 'kiwi']
print(re.split(r"\s+", "one two three four", maxsplit=2))  # stops after 2 splits
# ['one', 'two', 'three four']


# re.compile()
# Builds a reusable pattern object. Useful when the same pattern is used many times.
digits = re.compile(r"\d+")
print(digits)
# re.compile('\\d+')
print(digits.findall("a1 b22 c333"))
# ['1', '22', '333']
print(digits.search("no digits here at all 9"))
# <re.Match object; span=(22, 23), match='9'>

# re.escape()
# Escapes special characters(+, *, ?) so they are matched literally.
print(re.escape("1+1=2?"))
# 1\+1=2\?
print(re.search(re.escape("1+1"), "is 1+1 equal to 2?"))
# <re.Match object; span=(3, 6), match='1+1'>

# Match object methods
m = re.search(r"(\w+)@(\w+)\.com", "Mail me at sam@example.com today")
print(m.group())      # whole match
# sam@example.com
print(m.group(1))     # first group
# sam
print(m.group(2))     # second group
# example
print(m.groups())     # all groups as a tuple
# ('sam', 'example')
print(m.start(), m.end(), m.span())
# 11 26 (11, 26)
print(m.string)       # the original string
# Mail me at sam@example.com today

# Named groups (?P<name>...) and groupdict()
m = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})", "Released 2026-12 in Dec")
print(m.group("year"))
# 2026
print(m.groupdict())
# {'year': '2026', 'month': '12'}
print(m.groups())
# ('2026', '12')

# Metacharacters: special symbols with a meaning in patterns
print(re.findall(r".", "a.b"))       # . any single character except newline
# ['a', '.', 'b']
print(re.findall(r"a.c", "abc a c"))  # . matches only one character
# ['abc', 'a c']
print(re.findall(r"^Hi", "Hi there"))  # ^ start of string
# ['Hi']
print(re.findall(r"end$", "the end"))  # $ end of string
# ['end']
print(re.findall(r"\bcat\b", "cat catalog cat"))  # \b word boundary
# 1. cat. beginning of string. after 't', space, a non-word character
# 2. catalog. beginning: space, a non-word character, after t 'a', word character.
# ['cat', 'cat']
print(re.findall(r"a|b", "cab"))     # | OR
# ['a', 'b']

# Quantifiers: how many times the previous item repeats
print(re.findall(r"lo*", "l lo loo"))    # * zero or more
# ['l', 'lo', 'loo']
print(re.findall(r"lo+", "l lo loo"))    # + one or more
# ['lo', 'loo']
print(re.findall(r"colou?r", "color colour"))  # ? zero or one
# ['color', 'colour']
print(re.findall(r"\d{3}", "12 123 1234"))     # {n} exactly n
# ['123', '123']
print(re.findall(r"\d{2,4}", "1 12 123 12345"))  # {n,m} between n and m
# ['12', '123', '1234']
print(re.findall(r"\d{2,}", "1 12 123"))       # {n,} at least n
# ['12', '123']

# Greedy (default) vs lazy (add ?) quantifiers
html = "<b>bold</b>"
print(re.findall(r"<.+>", html))    # greedy: takes as much as it can
# ['<b>bold</b>']
print(re.findall(r"<.+?>", html))   # lazy: takes as little as it can
# ['<b>', '</b>']

# Character classes [ ]
print(re.findall(r"[aeiou]", "regex"))     # any one of these characters
# ['e', 'e']
print(re.findall(r"[a-z]+", "Abc Def"))    # range of characters
# ['bc', 'ef']
print(re.findall(r"[^0-9 ]+", "abc 123 de")) # ^ inside [ ] means NOT
# ['abc', 'de']
print(re.findall(r"[\w.]+", "john.doe x"))  # inside [ ], . is literal
# ['john.doe', 'x']

# Special sequences
text = "Tab\there 42 items_ok!"
print(text)
print(re.findall(r"\d", text))   # \d digit
# ['4', '2']
print(re.findall(r"\D", "a1b"))  # \D not a digit
# ['a', 'b']
print(re.findall(r"\w+", text))  # \w word character (letter, digit, _)
# ['Tab', 'here', '42', 'items_ok']
print(re.findall(r"\W", "a-b!"))  # \W not a word character
# ['-', '!']
print(re.findall(r"\s", text))   # \s whitespace (space, tab, newline)
# ['\t', ' ', ' ']
print(re.findall(r"\S+", text))  # \S not whitespace
# ['Tab', 'here', '42', 'items_ok!']
print(re.findall(r"\Bo\B", "foo o"))  # \B not a word boundary
# ['o']
print(re.findall(r"\Ago", "go ago go"))  # \A start of string only
# ['go']
print(re.findall(r"go\Z", "go ago"))  # \Z end of string only
# ['go']

# Groups ( ), non-capturing (?: ), backreference \1
print(re.findall(r"(ab)+", "ababx ab"))        # returns only the group
# ['ab', 'ab']
print(re.findall(r"(?:ab)+", "ababx ab"))      # (?: ) groups without capturing
# ['abab', 'ab']
print(re.search(r"(\w)\1", "bookkeeper").group())  # \1 repeats group 1
# oo
print(re.findall(r"(\w)\1", "bookkeeper"))
# ['o', 'k', 'e']

# Lookahead and lookbehind (match only if context fits, without including it)
print(re.findall(r"\d+(?= dollars)", "5 apples, 10 dollars"))  # (?= ) ahead
# ['10']
print(re.findall(r"\d+(?! dollars)", "10 dollars 20 euros"))   # (?! ) not ahead
# ['1', '20']
print(re.findall(r"(?<=\$)\d+", "cost $30 or 40"))           # (?<= ) behind
# ['30']
print(re.findall(r"(?<!\$)\b\d+", "cost $30 or 40"))         # (?<! ) not behind
# ['40']

# Flags: change how the pattern behaves (2nd argument or flags=)
print(re.findall(r"python", "Python PYTHON", re.IGNORECASE))  # re.I ignore case
# ['Python', 'PYTHON']
text = "first line\nsecond line"
print(re.findall(r"^\w+", text))               # without MULTILINE: only start
# ['first']
print(re.findall(r"^\w+", text, re.MULTILINE)) # re.M: ^ matches each line start
# ['first', 'second']
print(re.search(r"first.*line", text).group())          # . stops at newline
# first line
print(re.search(r"first.*line", text, re.DOTALL).group())  # re.S: . matches newline too
# first line
# second line
pattern = re.compile(r"""
    (\d{3})   # area code
    -         # dash
    (\d{4})   # number
""", re.VERBOSE)                                # re.X: allows spaces and comments
print(pattern.search("Call 555-1234").groups())
# ('555', '1234')
print(re.findall(r"\w+", "café", re.ASCII))    # re.A: only ASCII \w, \d, \s
# ['caf']
# Combine flags with |
print(re.findall(r"^hi$", "Hi\nhi", re.IGNORECASE | re.MULTILINE))
# ['Hi', 'hi']
# Inline flag: (?i) applies to the whole pattern
print(re.findall(r"(?i)python", "PyThon"))
# ['PyThon']
