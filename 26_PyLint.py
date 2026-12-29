# PyLint: a static analysis tool. It reads your code without running it and reports
# style problems, possible bugs, and overly complex code.
#
# Install:   pip install pylint
# Run:       pylint 26_PyLint.py
# It gives each message a score (out of 10) and a code, e.g.:
#   C0114 missing-module-docstring
#   C0103 invalid-name
#   W0612 unused-variable
#   C0301 line-too-long
#   W0621 redefined-outer-name
#   R0913 too-many-arguments

"""Module docstring: fixes C0114 (missing-module-docstring)."""

# # BAD: pylint warns about the name (C0103 invalid-name, a constant should be UPPER_CASE)
# pi_value = 3.14159

# # BAD: W0612 unused-variable, 'unused' is never read
# def area(radius):
#     unused = 0
#     return pi_value * radius * radius

# GOOD version
PI = 3.14159

def circle_area(radius):
    """Return the area of a circle with the given radius."""
    return PI * radius * radius

print(circle_area(2))
# 12.56636

# R0913 too-many-arguments: functions with too many parameters are hard to call.
# Fix by grouping related values, e.g. a dict, dataclass, or tuple.
def make_box(width, height):
    """Return the area of a rectangle."""
    return width * height

print(make_box(3, 4))
# 12

# Silencing a specific message when you have a good reason:
def legacy_name(X):  # pylint: disable=invalid-name
    """Keep the old parameter name for compatibility."""
    return X + 1

print(legacy_name(1))
# 2

# Use disable sparingly. Each disable hides a real signal.
# Pylint also rates the whole file. The closer to 10.00, the cleaner the code.
