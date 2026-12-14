
# Create class
class MyClass:
  x = 5

p1 = MyClass()
print(p1.x)


# Delete Objects
print("Object:")
del p1
#print(p1.x) -> this will give an error because p1 is deleted

#create multiple objects
p1 = MyClass()
p2 = MyClass()
p3 = MyClass()

print(p1.x)
print(p2.x)
print(p3.x)

# Note: Each object is independent and has its own copy of the class properties.


#pass statement
class Person:
  pass


#pYTHON __init__ Method

class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("Emil", 36)

print(p1.name)
print(p1.age)


#Why need __init__ ?

class Person:
  pass

p1 = Person()
p1.name = "Tobias"
p1.age = 25

print(p1.name)
print(p1.age)


# Default values init

class Person:
  def __init__(self, name, age=18):
    self.name = name
    self.age = age

p1 = Person("Emil")
p2 = Person("Tobias", 25)

print(p1.name, p1.age)
print(p2.name, p2.age)


#multiple parameters in init

class Person:
  def __init__(self, name, age, city, country):
    self.name = name
    self.age = age
    self.city = city
    self.country = country
    self.nmk = f"{name} {age} {city} {country}"

p1 = Person("Linus", 30, "Oslo", "Norway")

print(p1.name)
print(p1.age)
print(p1.city)
print(p1.country)
print(p1.nmk)
