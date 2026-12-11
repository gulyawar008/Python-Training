

#Set Items
#Set items are unordered, unchangeable, and do not allow duplicate values.


# Unordered - Unordered means that the items in a set do not have a defined order.
#Set items can appear in a different order every time you use them, and cannot be referred to by index or key.

# Unchangeable- Set items are unchangeable, meaning that we cannot change the items after the set has been created.

#Once a set is created, you cannot change its items, but you can remove items and add new items.

from doctest import Example


thisset = {"apple", "banana", "cherry"}
print(thisset)

thisset = {"apple", "banana", "cherry", "apple"}

print(thisset)

print("Demonstrating that duplicate items are not allowed in set***********************************")
#True and 1 is considered the same value:

thisset = {"apple", "banana", "cherry", True, 1, 2}

print(thisset)


#False and 0 is considered the same value:

thisset = {"apple", "banana", "cherry", False, True, 0}

print(thisset)


thisset = {"apple", "banana", "cherry"}

print(len(thisset))

#Set items can be of any data type:

#String, int and boolean data types:

set1 = {"apple", "banana", "cherry"}
set2 = {1, 5, 7, 9, 3}
set3 = {True, False, False}
print(set1)
print(set2)
print(set3)

# Mixed data types:
set4 = {"apple", 1, True}

myset = {"apple", "banana", "cherry"}
print(type(myset))


thisset = set(("apple", "banana", "cherry")) # note the double round-brackets
print(thisset)


#Access items 
thisset = {"apple", "banana", "cherry"}

for x in thisset:
    print(x)
#Check if "banana" is present in the set:
#Check if "banana" is present in the set:

thisset = {"apple", "banana", "cherry"}

print("banana" in thisset)


#Check if "banana" is NOT present in the set:

thisset = {"apple", "banana", "cherry"}
print("banana" not in thisset)


#Add items

thisset = {"apple", "banana", "cherry"}

thisset.add("orange")

print(thisset)

#Add multiple items to a set
thisset.update(["mango", "grape"])
print(thisset)

#Add any iterable
thisset = {"apple", "banana", "cherry"}
mylist = ["kiwi", "orange"]

thisset.update(mylist)

print(thisset)


#Remove items

#Remove "banana" by using the remove() method:
#If the item does not exist, remove() will raise an error.



thisset = {"apple", "banana", "cherry"}

thisset.remove("banana")

print(thisset)

#Remove "banana" by using the discard() method:
#If the item does not exist, discard() will NOT raise an error.

thisset = {"apple", "banana", "cherry"}

thisset.discard("banana")

print(thisset)

#Remove an item by using the pop() method:
#The pop() method removes the last item. Remember that sets are unordered, so you will not know what item that gets removed.

thisset = {"apple", "banana", "cherry"}

thisset.pop()

print(thisset)

#Clear all items in a set
thisset = {"apple", "banana", "cherry"}
thisset.clear()
print(thisset)

#Delete the set completely
thisset = {"apple", "banana", "cherry"}
del thisset