thislist = ["apple", "banana", "cherry"]

for x in thislist:
    print(x)

for i in range(len(thislist)):
    print(thislist[i])

thislist = ["pomelo", "mango", "dragonfruit"]
i = 0
while i < len(thislist):
    print(thislist[i])
    i = i + 1

# Using list comprehension to loop through the list
thislist = ["apple", "banana", "cherry"]
[print(x) for x in thislist]


fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
    if "a" in x:
        newlist.append(x)

print(newlist)


fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

newlist = [x for x in fruits if "a" in x]

print(newlist)

mylist =  [x for x in fruits if x != "apple"]
print(mylist)


# The condition is optional and can be omitted:
newlist = [x for x in fruits]
print(newlist)


# Iterable the iterable can be any iterable object, like a list, tuple, set etc.
newlist = [x for x in (1, 2, 3, 4, 5)]
print(newlist)



newlist = [x for x in range(10)]
print(newlist)

newlist = [x for x in range(10) if x < 5]
print(newlist)

newlist = [x.upper() for x in fruits]
print(newlist)


newlist = ['hello' for x in fruits]
print(newlist)


newlist = [x if x != "banana" else "orange" for x in fruits]
print(newlist)