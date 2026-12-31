# Object-Oriented Programming (OOP): grouping data and the functions that use it
# Class:     the blueprint
# Object:    one thing built from the blueprint (also called an instance)
# Attribute: a variable that belongs to an object
# Method:    a function that belongs to a class

# PART 1: A first class
class Dog:
    species = "Canis familiaris"        # class attribute: shared by all dogs

    def __init__(self, name, age):      # runs when an object is created
        self.name = name                # instance attributes: one per dog
        self.age = age

    def bark(self):                     # self is the object calling the method
        return f"{self.name} says Woof!"

    def birthday(self):
        self.age += 1


rex = Dog("Rex", 3)
bella = Dog("Bella", 5)
print(rex.bark())                       # Python runs Dog.bark(rex)
# Rex says Woof!
rex.birthday()
print(rex.age, bella.age)               # only rex changed
# 4 5
print(rex.species == bella.species)
# True


# PART 2: Common mistake, a mutable class attribute
class BadCart:
    items = []                          # one list shared by every cart!


class GoodCart:
    def __init__(self):
        self.items = []                 # a new list for each cart


cart_a, cart_b = BadCart(), BadCart()
cart_a.items.append("apple")
print(cart_b.items)
# ['apple']

cart_c, cart_d = GoodCart(), GoodCart()
cart_c.items.append("apple")
print(cart_d.items)
# []


# PART 3: Encapsulation, protecting data behind methods
# A leading underscore means "internal, please don't touch from outside".
# It is a convention only: Python does not block access.
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive")
        self._balance += amount

    def get_balance(self):
        return self._balance

    def __str__(self):                  # controls what print() shows
        return f"{self.owner}: {self._balance}"


account = BankAccount("Sally", 100)
account.deposit(50)
print(account)
# Sally: 150
try:
    account.deposit(-5)
except ValueError as error:
    print(error)
# Deposit must be positive


# PART 4: Inheritance, building a class on top of another one
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return "..."

    def describe(self):
        return f"{self.name}: {self.speak()}"


class Cat(Animal):                      # Cat gets everything from Animal
    def speak(self):                    # override: replace the parent version
        return "Meow"


class Parrot(Animal):
    def __init__(self, name, phrase):
        super().__init__(name)          # let the parent set the name
        self.phrase = phrase

    def speak(self):
        return self.phrase


# PART 5: Polymorphism, same method call but different behaviour
for animal in [Cat("Tom"), Parrot("Polly", "Hello!")]:
    print(animal.describe())
# Tom: Meow
# Polly: Hello!

print(isinstance(Cat("Tom"), Animal))
# True

# Practice: add a withdraw() method to BankAccount that raises ValueError
# when there is not enough money.
