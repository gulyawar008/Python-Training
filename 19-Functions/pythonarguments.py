#Arguments


from unicodedata import name


def my_function(fname):
    print(fname + " Refsnes")

my_function("Emil")
my_function("Tobias")
my_function("Linus")


#A parameter is the variable listed inside the parentheses in the function definition.

#An argument is the actual value that is sent to the function when it is called.


def my_function(name): # name is a parameter
  print("Hello", name)

my_function("Emil") # "Emil" is an argument


#Number of arguments
def my_function(fname, lname):
    print(fname + " " + lname)

my_function("Emil", "Refsnes")


'''
def my_function(fname, lname):
    print(fname + " " + lname)

my_function("Emil")

TypeError: my_function() missing 1 required positional argument: 'lname'

'''


def my_function(name = "friend"):
    print("Hello", name)

my_function("Emil")
my_function("Tobias")
my_function()

# Key word arguments  - also called kwargs in python docs

def my_function(animal, name):
    print("I have a", animal)
    print("My", animal + "'s name is", name)

my_function(animal = "dog", name = "Buddy")

my_function(name = "Buddy", animal = "dog")  # The order of arguments doesn't matter when using keyword arguments


# Positional arguments - When you call a function with arguments without using keywords, they are called positional arguments.
#Order matters with positional arguments

def my_function(animal, name):
    print("I have a", animal)
    print("My", animal + "'s name is", name)

my_function("dog", "Buddy")  # The order of arguments matters when using positional arguments
my_function("Buddy", "dog")  # This will produce incorrect output because the order of positional arguments matters


# Mix of positional and keyword arguments

def my_function(animal, name, age):
    print("I have a", age, "year old", animal, "named", name)

my_function("dog", name = "Buddy", age = 5)
my_function("dog",  age = 5, name = "Buddy")


# Passing Passing Different Data Types
# You can send any data type as an argument to a function (string, number, list, dictionary, etc.).

def my_function(fruits):
    for fruit in fruits:
        print(fruit)

my_fruits = ["apple", "banana", "cherry"]
my_function(my_fruits)


def my_function(person):
    print("Name:", person["name"])
    print("Age:", person["age"])

my_person = {"name": "Emil", "age": 25}
my_function(my_person)

# Return Values

def my_function(x):
    return x * 2

result = my_function(5)
print(result)

#Returning Different Data Types
# Functions can return any data type, including lists, tuples, dictionaries, and more.


def my_function():
    return ["apple", "banana", "cherry"]

my_list = my_function()
print(my_list)

def my_function():
    return {"name": "Emil", "age": 25}

my_person = my_function()
print(my_person)


def my_function():
    return (10, 20)

x, y = my_function()
print("x:", x)
print("y:", y)


#positional arguments only

def my_function(name, /):
    print("Hello", name)

my_function("Emil")

def my_function(name):
    print("Hello", name)

my_function(name = "Emil")


'''
TypeError: my_function() got some positional-only arguments passed as keyword arguments: 'name'
def my_function(name, /):
    print("Hello", name)

my_function(name = "Emil")
'''

#KKeywords Only Arguments
# You can specify that a function can have ONLY keyword arguments.

# To specify keyword-only arguments, add *, before the arguments:


def my_function(*, name):
    print("Hello", name)

my_function(name = "Emil")


#Without *,, you are allowed to use positional arguments even if the function expects keyword arguments:
def my_function(name):
  print("Hello", name)

my_function("Emil")


'''
error: TypeError: my_function() got some positional-only arguments passed as keyword arguments: 'name'
def my_function(*, name):
  print("Hello", name)

my_function("Emil")

'''


# Combining Positional-Only and Keyword-Only


def my_function(a, b, /, *, c, d):
  return a + b + c + d

result = my_function(5, 10, c = 15, d = 20)
print(result)