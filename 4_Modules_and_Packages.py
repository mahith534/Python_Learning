# Modules
lazy import mymodule as mx

mx.greeting("Mahith")
myname = mx.person1["name"]
print(myname)

# built-in modules
import platform
print(platform.system())
print(platform.version())
print(dir(platform))

from mymodule import person1 as p1
print(p1["name"])

# Packages
# numpy, pip install numpy
import numpy as np

arr = np.array([1.1, 2.1, 3.1])

newarr = arr.astype('i')

print(newarr)
print(newarr.dtype)