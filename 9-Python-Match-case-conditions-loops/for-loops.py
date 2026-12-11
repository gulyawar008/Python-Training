
# Demonstrating for loops in Python

fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)



    # strings
for char in "banana":
    print(char)


fruits = ["apple", "banana", "cherry"]
for x in fruits:
    print(x)
    if x == "banana":
        break


# Using the range () function
for i in range(6):
    print(i)


# The range() function defaults to 0 as a starting value, however it is possible to specify the starting value by adding a parameter: range(2, 6), which means values from 2 to 6 (but not including 6):
for x in range(2, 6):
    print(x)


# The range() function defaults to increment the sequence by 1, however it is possible to specify the increment value by adding a third parameter: range(2, 30, 3):
for x in range(2, 30, 3):
    print(x)



for x in range(6):
    print(x)
else:
    print("Finally finished!")

#  The else block will NOT be executed if the loop is stopped by a break statement.


# Nested loops
adj = ["red", "big", "tasty"]
fruits = ["apple", "banana", "cherry"]

for x in adj:
    for y in fruits:
        print(x, y)


#pass
for x in [0, 1, 2]:
    pass