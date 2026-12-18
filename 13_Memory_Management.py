# Scope
x = 300
def myfunc():
  x = 200
  print(x)
myfunc()
# 200
print(x)
# 300

# Global Keyword
x = 200
def myfunc():
  global x
  x = 300
myfunc()
# 300
print(x)
# 300

# nonlocal keyword
def myfunc1():
  x = "Jane"
  def myfunc2():
    nonlocal x
    x = "hello"
  myfunc2()
  return x
print(myfunc1())
# hello

# Variable LEGB Rules
# Local - Inside the current function
# Enclosing - Inside enclosing functions (from inner to outer)
# Global - At the top level of the module
# Built-in - In Python's built-in namespace
x = "global"
def outer():
  x = "enclosing"
  def inner():
    x = "local"
    print("Inner:", x)
  inner()
  print("Outer:", x)
outer()
print("Global:", x)
# Inner: local
# Outer: enclosing
# Global: global

# Memory Management
# Python creates objects in memory and variables hold references to those objects, they don't contain the objects themselves.
# In CPython (Standard Python implementation), memory management primarily involves:
# 1. Stack frames – function execution information and local references.
# 2. Heap – dynamically allocated Python objects.
# 3. Memory allocator – manages memory allocation and reuse.
def calculate():
    x = 100
    y = [10, 20, 30]
    return x
# When calculate() runs, - A function frame is created. Local variables x and y are references in that frame. 
# The integer and list objects are allocated in memory.
# CPython primarily uses reference counting to manage object lifetimes. 
# Whenever another variable or object references an object, its reference count generally increases.

import sys
a = [1, 2, 3]
print(sys.getrefcount(a))
# 2
b = a
print(sys.getrefcount(a))
# 3
# When its reference count reaches zero, CPython can release the object
# Reference counting has one important limitation: Circular References.
class Student:
    pass

a = Student()
b = Student()

a.friend = b
b.friend = a
del a
del b
# The objects still reference each other. Their reference counts don't become zero, objects are no longer reachable from your program.
# This is called a reference cycle. Python's cyclic garbage collector detects and collects unreachable reference cycles.

# Garbage Collection
import gc
print(gc.isenabled())
# True
gc.collect() # Manually trigger garbage collection.
gc.get_count() # Get the current collection counters.
gc.get_threshold() # Get the automatic collection thresholds.
gc.disable() # Temporary disable
gc.enable() # Enable

# Generational approach
# Python's cyclic garbage collector uses a generational approach.
# Most objects become unnecessary shortly after they are created. Objects that survive longer are more likely to continue surviving.
# Before 3.14: Gen 0(Newly tracked) - Young, Gen 1(Obj that survived collections) - Middle, Gen 2(Collected least frequently) - Old
# From 3.14: Gen 0 and Gen 2
# CPython's reference counting handles many objects immediately
# Cyclic GC handles unreachable reference cycles.
print(hasattr(gc, "collect"))
# True
print(callable(gc.collect))
# True

print("Default:", gc.get_threshold())
# Default: (2000, 10, 10)
gc.set_threshold(50000, 20, 20)
print("Updated:", gc.get_threshold())
# Updated: (50000, 20, 20)

# th0, th1, th2 is the set limit for gen 0, 1, and 2. (total new objects allocated) - (total objects freed). When this count reaches th0, Python scans Gen0 for reference cycles.
# Once gen0 reference cycles hit th1 times, gen 1 is scanned. Once gen1 reference cycles hit th2 times, gen 2 is scanned.

# Increasing thresholds, scan runs less often. Decreasing causes scans to run more often.
