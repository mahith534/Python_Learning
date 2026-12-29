# Type Checking: type hints document what values a function expects and returns.
# Python does NOT enforce hints at runtime. A checker like mypy reads them.
#
# Install:  pip install mypy
# Run:      mypy 27_Type_Checking.py

# Basic annotations on variables
name: str = "Sally"
age: int = 31
height: float = 1.68
is_active: bool = True

# Annotations on function parameters and return value
def add(a: int, b: int) -> int:
    return a + b

print(add(2, 3))
# 5

# Collections (Python 3.9+ can use built-in names directly)
def total_price(prices: list[float]) -> float:
    return sum(prices)

print(total_price([1.5, 2.5]))
# 4.0

# Dictionaries: dict[key_type, value_type]
scores: dict[str, int] = {"Sally": 90, "Speed": 75}

# Tuples with a fixed shape
point: tuple[int, int] = (3, 4)

# Optional values: the value can be the given type or None (Python 3.10+: X | None)
def find_user(user_id: int) -> str | None:
    users = {1: "Sally"}
    return users.get(user_id)

print(find_user(1))
# Sally
print(find_user(99))
# None

# Union of types (Python 3.10+)
def show_id(value: int | str) -> str:
    return f"ID: {value}"

print(show_id('7'))
# ID: 7
print(show_id(7))
# ID: 7

# Functions that return nothing
def log(message: str) -> None:
    print(message)

log("done")
# done

# Type aliases give a name to a complicated type
Vector = list[float]

def scale(v: Vector, factor: float) -> Vector:
    return [x * factor for x in v]

print(scale([1.0, 2.0], 3))
# [3.0, 6.0]

# Hints are not enforced: this runs without error at runtime,
# but mypy would report an error on the line below.
# add("2", 3)
