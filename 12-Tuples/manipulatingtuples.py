
# Changing Tuple Values
# Tuples are immutable, but you can convert them to a list, make changes, and convert back to a tuple.
x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)

print(x)

# Adding Items to a Tuple
# Since tuples are immutable, you cannot add items directly.
# You can convert the tuple to a list, add the item, and convert it back to a tuple.

x = ("apple", "banana", "cherry")
y = list(x)
y.append("orange")
x = tuple(y)

print(x)

#add tiple to tuple
thistuple = ("apple", "banana", "cherry")
y = ("orange",)
thistuple += y

print(thistuple)

# Removing Items from a Tuple
# Since tuples are immutable, you cannot remove items directly.
# You can convert the tuple to a list, remove the item, and convert it back to a tuple.

x = ("apple", "banana", "cherry")
y = list(x)
y.remove("banana")
x = tuple(y)

print(x)

# Deleting a Tuple
# You can delete an entire tuple using the del keyword.

thistuple = ("apple", "banana", "cherry")
del thistuple
#print(thistuple) #this will raise an error because the tuple no longer exists


#packing and unpacking tuples

# Packing a tuple:

fruits = ("apple", "banana", "cherry")

# Unpacking a tuple:

fruits = ("apple", "banana", "cherry")

(green, yellow, red) = fruits

print(green)
print(yellow)
print(red)

# The number of variables must match the number of values in the tuple, if not, you must use an asterisk to collect the remaining values as a list
# Example:

fruits = ("apple", "banana", "cherry", "orange")
(green, yellow, *rest) = fruits

print(green)
print(yellow)
print(rest)

fruits = ("apple", "mango", "papaya", "pineapple", "cherry")

(green, *tropic, red) = fruits

print(green)
print(tropic)
print(red)