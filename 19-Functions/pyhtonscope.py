def myfunc():
  x = 300
  print(x)

myfunc()

# print(x)  # This will raise an error because x is not defined in the global scope.]]

for i in range(5):
  y = i * 2
  print(y)

print(i)  # This will work because i is defined in the global scope after the loop.


# 2 imp cases - empty loop and list comprehension scoping

for k in range(0):
  pass
# print(k)  # NameError: name 'k' is not defined


# List comprehensions are the exception: In Python 3, comprehensions do have their own isolated scope, so the loop variable won't leak out:

squares = [x * x for x in range(5)]
# print(x)  # NameError: name 'x' is not define

print("********Function inside function********")
# function indide function
def myfunc():
  x = 300
  def myinnerfunc():
    print(x)
  myinnerfunc()

myfunc()

# Global Scope
# A variable created in the main body of the Python code is a global variable and belongs to the global scope.


x = 300

def myfunc():
  print(x)

myfunc()

print(x)


#The function will print the local x, and then the code will print the global x:

x = 300

def myfunc():
  x = 200
  print(x)

myfunc()

print(x)


# global keyword
# The global keyword allows you to modify a global variable inside a function.
print("********Global keyword********")
x = 300

def myfunc():
  global x
  x = 200

myfunc()
print(x)  # This will print 200 because the global x was modified inside the function.


# If you use the nonlocal keyword, the variable will belong to the outer function:
print("********Nonlocal keyword********")
def myfunc1():
  x = "Jane"
  def myfunc2():
    nonlocal x
    x = "hello"
  myfunc2()
  return x

print(myfunc1())


#Understanding the LEGB rule:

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