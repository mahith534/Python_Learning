# OOP Advanced: properties, class methods, dunder methods, abstract classes,
# dataclasses and composition. Read 31_OOP_Basics.py first.
from abc import ABC, abstractmethod
from dataclasses import dataclass, field


# PART 1: @property, a method that is used like an attribute
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius          # this already goes through the setter

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):           # runs on: temp.celsius = value
        if value < -273.15:
            raise ValueError("Below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):               # no setter, so it is read-only
        return self._celsius * 9 / 5 + 32


temp = Temperature(25)
print(temp.fahrenheit)                  # no brackets needed
# 77.0
try:
    temp.celsius = -300
except ValueError as error:
    print(error)
# Below absolute zero


# PART 2: @classmethod and @staticmethod
class User:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def from_string(cls, text):         # cls is the class: another way to create
        name, age = text.split(",")
        return cls(name, int(age))

    @staticmethod
    def is_adult(age):                  # no self or cls: just a related helper
        return age >= 18


user = User.from_string("Sally,31")
print(user.name, user.age, User.is_adult(user.age))
# Sally 31 True


# PART 3: Dunder (double underscore) methods connect objects to Python syntax
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):                 # text for developers, used inside lists
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):           # a + b
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):            # a == b
        if not isinstance(other, Vector):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)


print(Vector(1, 2) + Vector(3, 4))
# Vector(4, 6)
print(Vector(1, 2) == Vector(1, 2))     # would be False without __eq__
# True


# PART 4: Abstract classes, a contract that child classes must follow
class Shape(ABC):
    @abstractmethod
    def area(self):
        """Return the area of the shape."""


class Square(Shape):
    def __init__(self, side):
        self.side = side

    def area(self):
        return self.side ** 2


print(Square(4).area())
# 16
try:
    Shape()                             # cannot create an abstract class
except TypeError:
    print("Shape is abstract")
# Shape is abstract


# PART 5: Dataclasses write __init__, __repr__ and __eq__ for you
@dataclass
class Product:
    name: str
    price: float
    tags: list[str] = field(default_factory=list)   # a new list per object


pen = Product("Pen", 1.5)
print(pen)
# Product(name='Pen', price=1.5, tags=[])
print(pen == Product("Pen", 1.5))
# True


# frozen=True makes objects read-only
@dataclass(frozen=True)
class Point:
    x: int
    y: int


try:
    Point(1, 2).x = 10
except AttributeError:                  # FrozenInstanceError is a kind of this
    print("Point is read-only")
# Point is read-only


# PART 6: Composition, "has a" instead of "is a"
# Inheritance: a Cat IS an Animal.  Composition: a Car HAS an Engine.
class Engine:
    def start(self):
        return "Engine running"


class Car:
    def __init__(self, engine):
        self.engine = engine

    def start(self):
        return self.engine.start()


print(Car(Engine()).start())
# Engine running


# PART 7: Multiple inheritance and the MRO (method resolution order)
# Python searches the parents from left to right.
class Flyer:
    def move(self):
        return "fly"


class Swimmer:
    def move(self):
        return "swim"


class Duck(Flyer, Swimmer):
    pass


print(Duck().move())
# fly
print([cls.__name__ for cls in Duck.__mro__])
# ['Duck', 'Flyer', 'Swimmer', 'object']

# Practice: add a Circle class to PART 4, then print the total area
# of a list that mixes squares and circles.
