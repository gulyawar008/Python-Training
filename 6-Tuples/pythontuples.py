

mytuple = ("apple", "banana", "cherry")
print(mytuple)

# Creating a tuple without parentheses
# Tuples can also be created without the parentheses:

thistuple = "apple", "banana", "cherry"
print(thistuple)
# Tuples are immutable, meaning you cannot change their values after creation.
# Example:
# mytuple[1] = "blueberry"  # This will raise an error


#Tuple Items
#Tuple items are ordered, unchangeable, and allow duplicate values.

#Tuple items are indexed, the first item has index [0], the second item has index [1] etc.

#Ordered - When we say that tuples are ordered, it means that the items have a defined order, and that order will not change.
#Unchangeable - tuples are unchangeable, meaning that we cannot change, add or remove items after the tuple has been created.
#Allow duplicate values - Tuples allow duplicate values, meaning that two or more items can have the same value.

thistuple = ("apple", "banana", "cherry", "apple", "cherry")
print(thistuple)

thistuple = ("apple", "banana", "cherry")
print(len(thistuple))

# To create a tuple with only one item, you have to add a comma after the item, otherwise Python will not recognize it as a tuple.

thistuple = ("apple",)
print(type(thistuple))

#NOT a tuple
thistuple = ("apple")
print(type(thistuple))


# Create an Empty Tuple
# To create an empty tuple, use round brackets with no content.
emptytuple = ()
print(emptytuple)
print(type(emptytuple))


# Different types of tuples
tuple1 = ("apple", "banana", "cherry")
tuple2 = (1, 5, 7, 9, 3)
tuple3 = (True, False, False)


# A tuple with strings, integers and boolean values:

tuple1 = ("abc", 34, True, 40, "male")


mytuple = ("apple", "banana", "cherry")
print(type(mytuple))


# Using the tuple() constructor to create a tuple
thistuple = tuple(("apple", "banana", "cherry")) # note the double round-brackets
print(thistuple)
print(type(thistuple))




#Access Items
# You can access the list items by referring to the index number:
# Tuples work the same way as lists for accessing items by index.

thistuple = ("apple", "banana", "cherry")
print(thistuple[0])
print(thistuple[1])
print(thistuple[2])

# Negative indexing
# Negative indexing means start from the end
print(thistuple[-1])
print(thistuple[-2])
print(thistuple[-3])
    
thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(thistuple[2:5])

# Slice from the start
print(thistuple[:4])

# Slice to the end
print(thistuple[3:])

# Negative slicing
print(thistuple[-4:-1])

# Check if Item Exists
if "apple" in thistuple:
    print("Yes, 'apple' is in the tuple")
else:
    print("No, 'apple' is not in the tuple")