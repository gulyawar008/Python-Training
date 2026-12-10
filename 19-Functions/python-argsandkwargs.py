

# *args and **kwargs
# *args allows you to pass a variable number of positional arguments to a function.
# **kwargs allows you to pass a variable number of keyword arguments to a function.

# Arbitrary Arguments are often shortened to *args in Python documentation.

# Example of *args
import numbers


def my_function(*args):
    for arg in args:
        print(arg)

my_function(1, 2, 3, 4)


def my_function(*args):
    print("Type:", type(args))
    print("First argument:", args[0])
    print("Second argument:", args[1])
    print("All arguments:", args)

my_function("Emil", "Tobias", "Linus")


def my_function(greeting, *names):
    for name in names:
        print(greeting, name)

my_function("Hello", "Emil", "Tobias", "Linus")


def my_function(*numbers):
    total = 0
    for num in numbers:
        total += num
    return total

print(my_function(1, 2, 3))
print(my_function(10, 20, 30, 40))
print(my_function(5))




print("********Example of **kwargs ****************************")
# Example of **kwargs
def my_function(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

my_function(name="Emil", age=25)


def my_function(**myvar):
    print("Type:", type(myvar))
    print("Name:", myvar["name"])
    print("Age:", myvar["age"])
    print("All data:", myvar)

my_function(name = "Tobias", age = 30, city = "Bergen")

## Using kwargs using regular arguments

def my_function(username, **details):
    print("Username:", username)
    print("Additional details:")
    for key, value in details.items():
        print(" ", key + ":", value)

my_function("emil123", age = 25, city = "Oslo", hobby = "coding")



# Combining *args and **kwargs
# You can use both *args and **kwargs in the same function.

# The order must be:

# regular parameters
# *args
# **kwargs



def my_function(title, *args, **kwargs):
  print("Title:", title)
  print("Positional arguments:", args)
  print("Keyword arguments:", kwargs)

my_function("User Info", "Emil", "Tobias", age = 25, city = "Oslo")


#Unpacking list with *

def my_function(a, b, c):
  return a + b + c

numbers = [1, 2, 3]
result = my_function(*numbers) # Same as: my_function(1, 2, 3)
print(result)

# Unpacking dictionary with ** 
def my_function(a, b, c):
  return a + b + c

numbers_dict = {"a": 1, "b": 2, "c": 3}
result = my_function(**numbers_dict) # Same as: my_function(a=1, b=2, c=3)
print(result)