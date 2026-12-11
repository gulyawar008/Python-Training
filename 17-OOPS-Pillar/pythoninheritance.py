class Person:
  def __init__(self, fname, lname):
    self.firstname = fname
    self.lastname = lname

  def printname(self):
    print(self.firstname, self.lastname)

class seniorStudent(Person):
  def __init__(self, fname, lname, grade):
    super().__init__(fname, lname)
    self.grade = grade

class juniorStudent(Person):
  pass

#Use the Person class to create an object, and then execute the printname method:

x = Person("John", "Doe")
x.printname()


y = seniorStudent("Mike", "Olsen", "12th")
y.printname()
print(y.firstname, y.lastname)
print(y.grade)




#*************Method overriding*I***********************

class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self):
        print("Bark")



d = Dog()
d.sound()

a = Animal()
a.sound()

#*******************Multiple Inheritance********************

class Father:
   def __init__(self, fname, lname):
       self.firstname = fname
       self.lastname = lname

class Mother:
   def __init__(self, fname, lname):
       self.firstname = fname
       self.lastname = lname

class Child(Father, Mother):
   def __init__(self, fname, lname):
      super().__init__(fname, lname)

c = Child("Tom", "Smith")
print(c.firstname, c.lastname)


#**************************anothers inheritance example
class Base:
    def __init__(self):
        print("Base.__init__")

class Left(Base):
    def __init__(self):
        print("Left.__init__ start")
        super().__init__()            # Next in MRO -> Right (when instantiated as Child!)

class Right(Base):
    def __init__(self):
        print("Right.__init__ start")
        super().__init__()            # Next in MRO -> Base

class Child(Left, Right):
    def __init__(self):
        print("Child.__init__ start")
        super().__init__()            # Next in MRO -> Left

c = Child()

print(c.__class__.__mro__)
