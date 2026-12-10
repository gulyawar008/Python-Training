

# You cannot copy a list simply by typing list2 = list1, because: list2 will only be a reference to list1, and changes made in list1 will automatically also be made in list2.
a = ["apple", "banana", "cherry"]
b = a

b.append("orange")

print(a)
print(b)

thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
print(mylist)


thislist = ["apple", "banana", "cherry"]
mylist = list(thislist)
print(mylist)


thislist = ["apple", "banana", "cherry"]
mylist = thislist[:]
print(mylist)


print("Practicing different types of copy methods")
import copy

# Using deepcopy to copy a list
thislist = ["apple", "banana", "cherry"]
mylist = copy.copy(thislist)
print(mylist)

thislist[0] = "grape"
print(thislist)

mylist.append("kiwi")
print(mylist)
print(thislist)

#join list
#There are several ways to join, or concatenate, two or more lists in Python.

#One of the easiest ways are by using the + operator.



list1 = ["a", "b", "c"]
list2 = ["d", "e", "f"]
list3 = list1 + list2
print(list3)

# appending all the items from list2 into list1, one by one:
list1 = ["a", "b", "c"]
list2 = ["d", "e", "f"]
for item in list2:
    list1.append(item)
print(list1)


# using the extend() method:
list1 = ["a", "b", "c"]
list2 = ["d", "e", "f"]
list1.extend(list2)
print(list1)
