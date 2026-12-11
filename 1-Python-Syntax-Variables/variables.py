a = 1 # a is an integer
b = 5.22 # b is a floating point number
c = "River" # c is a string
d = False # d is a boolean variable
e = None # e is a none type variable


# **********************************Variable naming examples**********************************

x = 5
y = "John"
print(x)
print(y)

# Casting
# If you want to specify the data type of a variable, this can be done with casting.


x = str(3)    # x will be '3'
y = int(3)    # y will be 3
z = float(3)  # z will be 3.0

#Get the type of a variable
x = 5
y = "John"
print(type(x))
print(type(y))

#  Single or Double Quotes? - String variables can be declared either by using single or double quotes:

x = "John"
# is the same as
x = 'John'

#rules for variable naming in Python

a = 23
aaa = 435
harry = 34
sameer = 45
_samerr = 34

# @sameer = 56 # Invalid due to @ symbol
# s@meer # Invalid due to @ symbol

# Multi-word variable names should be written in snake_case
# Camel Case - Each word, except the first, starts with a capital letter:

myVariableName = "John"

# Pascal Case -  Each word starts with a capital letter:

MyVariableName = "John"

# Snake Case - Each word is separated by an underscore character:
my_variable_name = "John"

# Kebab case
# user-first-name -> URLs, CSS properties/classes, HTML attributes, filenames



# Assign Multiple Values to Multiple Variables
x = y = z = "Orange"
print(x)
print(y)
print(z)

x, y, z = "Orange", "Banana", "Cherry"
print(x)
print(y)
print(z)

fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(x)
print(y)
print(z)

x = "Python "
y = "is "
z = "awesome"
print(x + y + z)

x = "Python"
y = "is"
z = "awesome"
print(x, y, z)

x = 5
y = "John"
print(x, y)



#***********************Global Varibles **********************

# GLobal Variables

x = "awesome"

def myfunc():
    print("Python is " + x)

myfunc()

x = "awesome"

def myfunc():
    x = "fantastic"
    print("Python is " + x)


myfunc()

print("Python is " + x)


# To create a global variable inside a function, you can use the global keyword.

def myfunc():
    global y
    y = "fantastic"

myfunc()

print("Python is " + y)