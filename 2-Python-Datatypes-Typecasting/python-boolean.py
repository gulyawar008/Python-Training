print(10 > 9)
print(10 == 9)
print(10 < 9)
print(10 != 9)


# When you run a condition in an if statement, Python returns True or False:

a = 200
b = 33

if b > a:
    print("b is greater than a")
else:
    print("b is not greater than a")



# Evaluate Values and Variables

print(bool("Hello"))
print(bool(15))

x = "Hello"
y = 15
print(bool(x))
print(bool(y))


# Most Values are True
# Almost any value is evaluated to True if it has some sort of content.
# Any string is True, except empty strings.
# Any number is True, except 0.
# Any list, tuple, set, and dictionary are True, except empty ones.


print(bool([1, 2, 3]))
print(bool("abc"))
print(bool(123))
print(bool(["apple", "cherry", "banana"]))


# Some Values are False
# In fact, there are not many values that evaluate to False, except empty values, such as (), [], {}, "", the number 0, and the value None. 

print(bool(False))
print(bool(""))
print(bool(0))
print(bool(()))
print(bool([]))
print(bool({}))
print(bool(None))


# One more value, or object in this case, evaluates to False, and that is if you have an object that is made from a class with a __len__ function that returns 0 or False:

class MyClass:
    def __len__(self):
        return 0

my_object = MyClass()
print(bool(my_object))  # Output: False



# Functions can Return a Boolean

def myFunction():
    return True

print(myFunction())

# You can execute code based on the Boolean answer of a function:

def myFunction() :
    return True

if myFunction():
    print("YES!")
else:
    print("NO!")

# Python also has many built-in functions that return a boolean value, like the isinstance() function, which can be used to determine if an object is of a certain data type:
# Check if an object is an integer or not:

x = 200
print(isinstance(x, int))
