# **********************************Operators**********************************
# - [Arithmetic operators]
#- [Assignment operators]
#- [Comparison operators]
#- [Logical operators]
#- [Identity operators]
#- [Membership operators]
#- [Bitwise operators]


# ***Arithmetic Operators
a = 7
b = 4


print("Addition: ", a + b)
print("Subtraction: ", a - b)
print("Multiplication: ", a * b)
print("Division: ", a / b)
print("Modulus: ", a % b)
print("Exponentiation: ", a ** b)
print("Floor Division: ", a // b)


# ***Assignment Operators
a = 4-2 # Assign 4-2 in a
print(a)
b = 6
# b += 3 # Increment the value of b by 3 and then assign it to b
print("Increment the value of b by 3 ", b)
b *= 2
print("Multiply the value of b by 2 ", b)
b /= 2
print("Divide the value of b by 2 ", b)
b %= 4
print("Modulus of the value of b by 2 ", b)
b **= 2
print("Exponentiation of the value of b by 2 ", b)
b //= 2
print("Floor division of the value of b by 2 ", b)

x = 5
x &= 3
print("Bitwise AND of x with 3 ", x) 
x |= 2
print("Bitwise OR of x with 2 ", x)
x ^= 1
print("Bitwise XOR of x with 1 ", x)   
x <<= 2
print("Bitwise left shift of x by 2 ", x)

x >>= 1
print("Bitwise right shift of x by 1 ", x)

print(i := 3)

# Walrus Operator (:=) Example
numbers = [1, 2, 3, 4, 5]

if (count := len(numbers)) > 3:
    print(f"List has {count} elements")

#*** Comparison Operators

d = 5==5
print(d)

x = 5
y = 3

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)

# Chaining Comparison Operators
x = 5
print("Chaining comparison: 1 < x < 10 is", 1 < x < 10)

print("Chaining comparison: 1 < x and x < 10 is", 1 < x and x < 10)

# **** Logical Operators

e = True or False

# Truth table of 'or'
print("True or False is ", True or False)
print("True or True is ", True or True)
print("False or True is ", False or True)
print("False or False is ", False or False)

# Truth table of 'and'
print("True and False is ", True and False)
print("True and True is ", True and True)
print("False and True is ", False and True)
print("False and False is ", False and False)

print(not(True))

x = 5

print(x > 0 and x < 10)


print(x < 5 or x > 10)

print(not(x > 3 and x < 10))


# ***Identity Operators - Used to compare the memory location of two objects - is and is not
print("**********Identity Operators***************")
x = 5668
y = 5668
print("x is y", x is y)
print("x is not y", x is not y)

x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print("x is z", x is z)
print("x is y", x is y)
print("x == y", x == y)


# Difference Between is and ==
# is - Checks if both variables point to the same object in memory
# == - Checks if the values of both variables are equal

x = [1, 2, 3]
y = [1, 2, 3]

print("x == y", x == y)
print("x is y", x is y)

