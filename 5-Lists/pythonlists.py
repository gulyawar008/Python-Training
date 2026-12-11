thislist = ["apple", "banana", "cherry"]
print(thislist)
print(thislist[0])
# Lists are ordered, changeable, and allow duplicate values.

# Ordered
# When we say that lists are ordered, it means that the items have a defined order, and that order will not change.
# If you add new items to a list, the new items will be placed at the end of the list.
# Note: There are some list methods that will change the order, but in general: the order of the items will not change.


#Changeable
# The list is changeable, meaning that we can change, add, and remove items in a list after it has been created.

# Allow duplicate values
thislist = ["apple", "banana", "cherry", "apple", "cherry"]
print(thislist)


thislist = ["apple", "banana", "cherry"]
print(len(thislist))


# List items can be of any data type
# String, int and boolean data types:

list1 = ["apple", "banana", "cherry"]
list2 = [1, 5, 7, 9, 3]
list3 = [True, False, False]

# A list can contain different data types
list4 = ["apple", 1, True]

print(list1)
print(list2)
print(list3)
print(list4)

print(type(list1))


# Using the list() constructor to make a List:

thislist = list(("apple", "banana", "cherry")) # note the double round-brackets
print(thislist)

#Access Items
# You can access the list items by referring to the index number:
print("Accessing list items by index:")
thislist = ["apple", "banana", "cherry"]
print(thislist[0])
print(thislist[1])
print(thislist[2])

# Negative indexing
# Negative indexing means start from the end
print(thislist[-1])
print(thislist[-2])
print(thislist[-3])

thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:5])

# Slice from the start
print(thislist[:4])

# Slice to the end
print(thislist[3:])

# Negative slicing
print(thislist[-4:-1])

# Check if Item Exists
if "apple" in thislist:
    print("Yes, 'apple' is in the list")
else:
    print("No, 'apple' is not in the list")