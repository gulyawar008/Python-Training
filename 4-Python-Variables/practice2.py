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