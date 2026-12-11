# Decorators


# Before using @, see how Python treats functions like any other value (like numbers or strings):
def greet(name):
    return f"Hello, {name}"

# 1. Assign a function to a variable (notice: NO parentheses!)
say_hi = greet          # say_hi and greet point to the SAME function object
print(say_hi("Alice"))  # Hello, Alice

# 2. Pass a function as an argument, and return an inner function
def outer(func):
    def inner():
        print("Before calling func")
        func()          # inner "remembers" `func` via a closure!
        print("After calling func")
    return inner        # return the inner function object (without calling it)


def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Hello Sally"

print(myfunction())

'''

def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction(nam):
  return "Hello " + nam

print(myfunction("John"))

'''



def changecase(func):
  def myinner():
    return func().upper()
  return myinner



@changecase
def say_hello():
  return "Hello World"

print(say_hello())


#Handling Arguments & Return Values (*args, **kwargs, return)

#The simple wrapper() above breaks if say_hello takes arguments or returns a value. To make a universal wrapper that works with any function signature:


def log_calls(func):
    def wrapper(*args, **kwargs):          # 1. Accept ANY positional & keyword args
        print(f"Calling {func.__name__} with {args}, {kwargs}")
        result = func(*args, **kwargs)     # 2. Unpack & forward them; capture return value
        print(f"{func.__name__} returned {result}")
        return result                      # 3. Return the result back to the caller!
    return wrapper
@log_calls
def add(a, b):
    return a + b

total = add(3, b=5)



#Decprator with arguments
import functools

def repeat(times):                           # Level 1: Decorator Factory
    def decorator(func):                     # Level 2: Actual Decorator
        @functools.wraps(func)
        def wrapper(*args, **kwargs):        # Level 3: Wrapper (runs on every call)
            result = None
            for _ in range(times):           
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(times=3)
def ping(host):
    print(f"Pinging {host}...")

ping("localhost")



# multiple decorator
def decorator1(func):
    def wrapper():
        print("Decorator 1 - Before")
        func()
        print("Decorator 1 - After")
    return wrapper
 
 
def decorator2(func):
    def wrapper():
        print("Decorator 2 - Before")
        func()
        print("Decorator 2 - After")
    return wrapper
 
# D1 -> func(which have one more decor that will execute) -> D2 -> func(hello) -> D2(return) -> D1(return) -> end
@decorator1
@decorator2
def greet():
    print("Hello")
 
greet()