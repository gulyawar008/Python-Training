class Employee:
    company = "Acme"       # Class attribute (shared)
    headcount = 0          # Class attribute (shared counter)

    def __init__(self, name: str):
        self.name = name   # Instance attribute (unique per object)
        Employee.headcount += 1  # Explicitly modify on Class, NOT `self`!


e1 = Employee("Asha")
e2 = Employee("Rohan")

print(e1.company, e2.company)  
print(Employee.headcount)     

# --- INSTANCE SHADOWING ---
e1.company = "Beta"           

print(e1.company)             
print(e2.company)              
print(Employee.company)        

print(e1.__dict__)            
print(e2.__dict__)            

del e1.company                
print(e1.company)              
print(e2.company)
print(e1.__dict__)             
print(Employee.__dict__)       





print("*****************************examplwe to Data Descriptor priority is 1st *********************************")

class Product:
    def __init__(self, price):
        self._price = price

    @property
    def price(self):
        print("-> Calling @property getter (Data Descriptor)")
        return self._price

    @price.setter
    def price(self, value):
        if value < 0:
            raise ValueError("Price cannot be negative")
        self._price = value

    
item = Product(100)
item2 = Product(200)

print(item2.__dict__)
item2.price = 499
print(item2.__dict__)

# Manually force a 'price' key into the instance's __dict__
item.__dict__["price"] = 9999

print("Instance __dict__:", item.__dict__)
# Output: Instance __dict__: {'_price': 100, 'price': 9999}

# Now read item.price:
print("item.price returns:", item.price)
# Output:
# -> Calling @property getter (Data Descriptor)
# item.price returns: 100

print(item)


#**************Bug 1 ***************************

class Employee:
    headcount = 0

    def __init__(self):
        self.headcount += 1  # Updates the shared class attribute

e1 = Employee()
e2 = Employee()

print(Employee.headcount)  
print(e1.headcount)        
print(e2.headcount)        


#*********** Bug 1 Explanation ***********
# In the above code, `self.headcount += 1` creates an instance attribute `headcount` for each object.
# It does NOT modify the class attribute `Employee.headcount`.

# Solution to Bug 1: Use the class name to update the class attribute inside __init__ instead of self.

class Employee:
    headcount = 0

    def __init__(self):
        Employee.headcount += 1  # Updates the shared class attribute

e1 = Employee()
e2 = Employee()

print(Employee.headcount)  # 2
print(e1.headcount)        # 2 (reads from Employee.headcount)
print(e2.headcount)        # 2 (reads from Employee.headcount)



#*****Bug2***************

class Team:
    members = []  # Shared mutable class attribute (usually a bug!)

t1, t2 = Team(), Team()
t1.members.append("Alice") 
t2.members.append("Bob")
print(t2.members)           

print(t1.members)          


# Bug 2 Explanation:
# The `members` list is shared across all instances of Team because it's a class attribute.
# Mutating it through one instance affects all other instances.
# To avoid this, use an instance attribute for members:

#****************SOln**************************

class Team:
    def __init__(self):
        self.members = []  # Instance attribute, unique to each object

t1, t2 = Team(), Team()
t1.members.append("Alice")
t2.members.append("Bob")
print(t1.members)  
print(t2.members)  



print("-----")

#************Second version of bug 2 *I***********************
#Why Rebinding (=) Makes It Even More Confusing


class Team:
    members = []  # BUG: One shared list for ALL teams

    def __init__(self, name):
        self.name = name

engineering = Team("Engineering")
marketing = Team("Marketing")



engineering.members.append("Alice")
marketing.members.append("Charlie")

engineering.members = ["Bob"]  # Creates a private list ONLY on engineering

print(engineering.members)  # ['Bob']              (reads engineering.__dict__)
print(marketing.members)    # ['Alice', 'Charlie'] (still reads Team.members)



from classes import Car

car = Car("Toyota", "Camry")
print(car) 