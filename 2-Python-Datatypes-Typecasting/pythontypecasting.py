#***************************Python Type Casting*********************************

# Integer Casting
print(int(49.7))
print(int("42"))

# Float Casting
print(float(1))
z = float("3")   # z will be 3.0
w = float("4.2") # w will be 4.2
print(z)
print(w)

# String Casting
print(str("hello"))
print(str(True))
print(str(100))
print(str(3.14))

# Boolean Casting
b = bool("hi")   # b will be True
print(b)
print(bool(0))
print(bool("0"))
print(bool(""))



# List Casting
print(list())
print(list("abc"))


# Tuple, Set, and Dictionary Casting
print(tuple())
print(tuple([1,2]))

print(set())
print(set([1,1,2]))

print(dict())
print(dict([("a",1)]))

print(complex())
print(complex(2, 3))


# Implicit Type Casting

# (`bool` → `int` → `float` → `complex`).

x = 5       # int
y = 2.5     # float
z = x + y   # z will be float because of implicit type casting
print(z)

print(5 + 2.0)        # 7.0  (int -> float)
print(True + True)    # 2    (bool -> int)
print(3 + 2j)         # (3+2j)


print(True/True)   # 1.0  (bool -> int -> float)
print(True*True)   # 1    (bool -> int)
    

print(issubclass(bool, float))
print(issubclass(bool, int))
print(issubclass(int, float))
print(issubclass(float, complex))
print(issubclass(int, complex))
print(issubclass(bool, complex))