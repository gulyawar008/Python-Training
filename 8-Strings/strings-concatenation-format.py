a = "Hello"
b = "World"
c = a + b
print(c)


a = "Hello"
b = "World"
c = a + " " + b
print(c)

"""
in this example, we are trying to concatenate a string with an integer, which will produce an error.

age = 36
#This will produce an error:
txt = "My name is John, I am " + age
print(txt)
"""

age = 36
#This will produce an error:
txt = "My name is John, I am " + str(age)
print(txt)

print("Create an f-string:")

age = 36
txt = f"My name is John, I am {age}"
print(txt)

price = 59
txt = f"The price is {price} dollars"
print(txt)

print("Display the price with 2 decimals:")

price = 59
txt = f"The price is {price:.2f} dollars"
print(txt)

txt = f"The price is {20 * 59} dollars"
print(txt)



a = "Hello"
b = "World"
c = f"{a} {b}"
print(c)

print("Using str.format()")
c = "{} {}".format(a, b)
print(c)

print("Using str.format() with positional arguments")
c = "{1} {0}".format(a, b)
print(c)

print("Using str.format() with keyword arguments")
c = "{a} {b}".format(a=a, b=b)
print(c)


c = "{b} {a}".format(a=a, b=b)
print(c)

print("Using f-strings")
c = f"{b} {a}"
print(c)

print("Using f-strings with multiple repetitions")
c = f"{a} {b} {a}"
print(c)

c = f"{b} {a} {b}"
print(c)

c = f"{a} {b} {a} {b}"
print(c)

c = f"{b} {a} {b} {a}"
print(c)

