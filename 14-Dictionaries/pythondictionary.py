



##********* Dictionary**********************************************************
## Dictionaries are used to store data values in key:value pairs.
## A dictionary is a collection which is ordered*, changeable and do not allow duplicates.

## As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.

## Dictionaries are written with curly brackets, and have keys and values:


thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
print(thisdict)



thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964
}
print(thisdict["brand"])
print(thisdict["year"])


## Ordered or Unordered?
## As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.

## When we say that dictionaries are ordered, it means that the items have a defined order, and that order will not change.

## Unordered means that the items do not have a defined order, you cannot refer to an item by using an index.

## Changeable
## Dictionaries are changeable, meaning that we can change, add or remove items after the dictionary has been created.

## Duplicates Not Allowed
## Dictionaries cannot have two items with the same key:

## Example
## Duplicate values will overwrite existing values:

thisdict = {
    "brand": "Ford",
    "model": "Mustang",
    "year": 1964,
    "year": 2020
}
print(thisdict)


## Dictionary Length
## To determine how many items a dictionary has, use the len() function:

print(len(thisdict))



## Dictionary Items - Data Types
## The values in dictionary items can be of any data type:


thisdict = {
    "brand": "Ford",
    "electric": False,
    "year": 1964,
    "colors": ["red", "white", "blue"]
}


## type()
## From Python's perspective, dictionaries are defined as objects with the data type 'dict':
print(type(thisdict))




## The dict() Constructor
## It is also possible to use the dict() constructor to make a dictionary.


thisdict = dict(name = "John", age = 36, country = "Norway")
print(thisdict)

## Accessing Items

mydict = {
    "brand": "RedBull",
    "model": "Mustang",
    "year": 1964
}

print(mydict["brand"])

x = mydict.get("model")
print(x)

x = thisdict.keys()
print(x)


car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.keys()

print(x) #before the change

car["color"] = "white"

print(x)


x = thisdict.values()
print("Values:", x)

car = {
"brand": "Ford",
"model": "Mustang",
"year": 1964
}

x = car.values()

print(x) #before the change

car["year"] = 2020

print(x)

# check if key exists
if "model" in car:
    print("Yes, 'model' is a key in the car dictionary.")
