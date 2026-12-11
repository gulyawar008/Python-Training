# This page shows you how to use LISTS as ARRAYS, however, to work with arrays in Python you will have to import a library, like the NumPy library.

cars = ["Ford", "Volvo", "BMW"]

x = cars[0]
print(x)

#modify

cars[0] = "Toyota"

print(cars)

for x in cars:
  print(x)

#add element
cars.append("Mercedes")
print(cars)

x = len(cars)
print(x)

#remove element
cars.remove("Volvo")
print(cars)

cars.pop(1)
print(cars)

#clear the list
cars.clear()
print(cars)