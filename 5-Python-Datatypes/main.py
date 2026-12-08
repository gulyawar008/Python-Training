#DataTypes in Python
# Python supports various data types, including text numeric, sequence, mapping, set, boolean, binary, and None types.
# Text Type: str
#Numeric types include int, float, and complex.
# Sequence types include list, tuple, and range.
# Mapping type includes dict.
# Set types include set and frozenset.
# Boolean type includes bool.
# Binary types include bytes, bytearray, and memoryview.
# None type includes None.


# ***************Numerice - Integers, Floats and Complex Numbers

x = 6+0j

#display x:
print(x)

#display the data type of x:
print(type(x)) 

print(x.imag) 
print(x.real) 

# Integer
y = 5
print(y)
print(type(y))

# Float
z = 5.0
print(z)
print(type(z))

# Complex Number
c = 3 + 4j
print(c)
print(type(c))


#******************Sequence Types:

list_example = [1, 2, 3]
print(list_example)
print(type(list_example))

# Tuple
tuple_example = (1, 2, 3)
print(tuple_example)
print(type(tuple_example))

# range
range_example = range(5)
print(range_example)
print(list(range_example))
print(type(range_example))

# **************Mapping Type

# Dictionary
dict_example = {"name": "Alice", "age": 25}
print(dict_example)
print(type(dict_example))


#***************Set Types

# Set
set_example = {1, 2, 3}
print(set_example)
print(type(set_example))

# Frozen Set
frozen_set_example = frozenset([1, 2, 3])
print(frozen_set_example)
print(type(frozen_set_example))


# ***************Boolean Type
x = True

#display x:
print(x)

#display the data type of x:
print(type(x)) 

# ***************Binary Types:

# Byte
# Bytes are immutable sequences of bytes.
x = b"Hello"
y = bytes(4)
print(x)
print(type(x)) 
print(y)
print(type(y)) 

# Byte Array
# Byte arrays are mutable sequences of bytes.
x = bytearray(b"Hello")
y = bytearray(4)
print(x)
print(type(x)) 
print(y)
print(type(y)) 

# Memory View
# Memory views allow you to access the internal data of an object that supports the buffer protocol without copying.
x = memoryview(b"Hello")
p = memoryview(y)
print(x)
print(type(x)) 
print(p)
print(type(p)) 

#*********None Type

x = None

print(x)
print(type(x)) 




