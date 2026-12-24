# Writing Comments
# Comments explain WHY code does something. The code itself should show WHAT it does.

# Good: says why
# Retry twice because the server sometimes times out on the first request.
retries = 2

# Bad: repeats what the code already says
# Set retries to 2
retries = 2

# Inline comments: put them at least two spaces after the code, start with "# "
total = 0  # running total for the invoice

# Block comments: a short paragraph above the code it describes
# Apply a 10% discount to orders over 100.
# Discounts below this threshold are not supported by the store.
order_total = 120
if order_total > 100:
    order_total *= 0.9
print(order_total)
# 108.0

# Comment out code temporarily (remove it once you know you don't need it)
# print("debug info")

# TODO / FIXME markers are searched for by many editors and linters
# TODO: move the discount rate into a config file
discount_rate = 0.1

# Docstrings: a string as the first line of a module, function or class.
# They are not ignored like comments: Python stores them and help() shows them.
def add(a, b):
    """Return the sum of a and b.

    Args:
        a: first number
        b: second number
    """
    return a + b

print(add.__doc__)
# Return the sum of a and b.
#
# Args:
#     a: first number
#     b: second number
# (Python removes the common indentation from docstrings, so the lines print flush left)

# Keep comments up to date. A wrong comment is worse than none.
# Bad example (commented out so the file still runs):
# Multiply by 2 to convert to dollars   <- wrong if the code now multiplies by 3
