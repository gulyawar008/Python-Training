
# Access Class Properties
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("Emil", 36)

print(p1.name)
print(p1.age)


# modify properties

class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("Tobias", 25)
print(p1.age)

p1.age = 26
print(p1.age)


# Delete Properties
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("Linus", 30)

del p1.age

print(p1.name) # This works
# print(p1.age) # This would cause an error


# Class Properties vs Object Properties

class Person:
  species = "Human" # Class property

  def __init__(self, name):
    self.name = name # Instance property

p1 = Person("Emil")
p2 = Person("Tobias")

print(p1.name)
print(p2.name)
print(p1.species)
print(p2.species)


# Modifying Class Properties
class Person:
  lastname = ""

  def __init__(self, name):
    self.name = name

p1 = Person("Linus")
p2 = Person("Emil")

Person.lastname = "Refsnes"

print(p1.lastname)
print(p2.lastname)


#add New Properties

class Person:
  def __init__(self, name):
    self.name = name

p1 = Person("Tobias")

p1.age = 25
p1.city = "Oslo"

print(p1.name)
print(p1.age)
print(p1.city)




# Removing the Class Property  
class Person:
  lastname = "Refsnes"

  def __init__(self, name):
    self.name = name

p1 = Person("Linus")
p2 = Person("Emil")

del Person.lastname

print(p1.name)
# print(p1.lastname) # This would cause an error


# Remove Property from a Specific Object  
class Person:
  lastname = "Refsnes"

  def __init__(self, name):
    self.name = name

p1 = Person("Linus")
p2 = Person("Emil")

p1.lastname = "Refsnes"  # This modifies the property only for p1

del p1.lastname  # This removes the property from p1

print(p2.lastname)  # This still works
# print(p1.lastname)  # This would cause an error


# Use the delkeyword to delete a property from an object:
class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p1 = Person("John", 36)

# del p1.age  # This would delete the age property

# You can also delete the entire object:
del p1  # This would delete the entire p1 object


