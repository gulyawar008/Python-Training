
print("Hello World")

if 5 > 2:
  print("Five is greater than two!")


print("Zero"); 
print("one"); print("two")



print("This will work!")
print('This will also work!')


# Print Numbers
print(123)
print(3.14)

print(3 + 3)
print(2 * 5)

# Print Without a New Line

print("Hello World!", end=" ")
print("I will print on the same line.")

# Mix Text and Numbers
print("I am", 35, "years old.")

# the Python `[input()]` function has a `prompt` parameter, which acts as a message you can put in front of the user input, on the same line.
# Example -  Add a message in front of the user input:

name = input("Enter your name:")  
print(f"Hello {name}")


print("Enter any number: ")
number = input()
print("You entered: ", number)

text = input("Enter some text: ")
print(text)



#******************Comments********************


# Comments
# Single-line comment
# This is a comment in Python
# Multi-line comment - Python does not really have a syntax for multiline comments.
# Consecutive `#` Symbols can be used for multi-line comments as well
# You can use triple quotes for multi-line comments as shown below:



"""
This is a comment
written in
more than just one line
"""
print("Hello, World!")


query = """
SELECT id, name
FROM users
WHERE active = 1;
"""

print(query)

msg = """He said, "It's working!" """
print(msg)


def add(a, b):
    """Return the sum of two integers."""
    return a + b

print(add(6,8))
print(add.__doc__)


print("**********Python-User Input**********")

# Python stops executing when it comes to the input() function, and continues when the user has given some input.
print("Enter your name:")
name = input()
print(f"Hello {name}")

name = input("Enter your name:")
print(f"Hello {name}")


import math

x = input("Enter a number:")


y = math.sqrt(float(x))

print(f"The square root of {x} is {y}")

