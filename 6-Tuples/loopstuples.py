

thistuple = ("apple", "banana", "cherry")
for x in thistuple:
    print(x)

thistuple = ("apple", "banana", "cherry")
for i in range(len(thistuple)):
    print(thistuple[i])

thistuple = ("apple", "banana", "cherry")
i = 0
while i < len(thistuple):
    print(thistuple[i])
    i = i + 1


# Looping through a tuple using enumerate to get index and value
thistuple = ("apple", "banana", "cherry")
for index, value in enumerate(thistuple):
    print(index, value)


#join tuple elements 



tuple1 = ("a", "b" , "c")
tuple2 = (1, 2, 3)

tuple3 = tuple1 + tuple2
print(tuple3)


fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2

print(mytuple)

# Joining tuple elements into a string
thistuple = ("apple", "banana", "cherry")
joined_string = ", ".join(thistuple)
print(joined_string)