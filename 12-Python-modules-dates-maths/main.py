import mymodule

mymodule.greeting("Jonathan")
mymodule.farewell("Jonathan")

a = mymodule.person1["age"]
print(a)


import mymodule as mx

a = mx.person1["age"]
print(a)

mx.introduction("Jonathan")

#Built-in modules

import math
print(math.sqrt(16))
print(math.pi)

import random
print(random.randint(1, 10))

import datetime
print(datetime.datetime.now())

import os
print(os.getcwd())

import platform

x = platform.system()
print(x)

# There is a built-in function to list all the function names (or variable names) in a module. The dir() function:

x = dir(platform)
print(x)

print(dir(list))


from mymodule import person1

print (person1["age"])

from mymodule import greeting, farewell

greeting("Jonathan")
farewell("Jonathan")