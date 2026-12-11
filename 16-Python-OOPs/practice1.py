
class Car:
    pass  # Empty blueprint

c1 = Car()  
c2 = Car()  

print(c1 is c2)          
print(isinstance(c1, Car))  


# Each normal object stores its attributes in a dictionary: __dict__
c1.brand = "Toyota"
print(c1.__dict__)       # {'brand': 'Toyota'}
print(c2.__dict__)       # {} (c2 is unaffected)

# Classes themselves are objects of type `type`
print(type(c1))          # <class '__main__.Car'>
print(type(Car))         # <class 'type'>


class Human:
    def __init__(self, name, country, id):
        self.name = name
        self.country = country
        self.id = id

    def __str__(self):
        return f"Human(name={self.name}, country={self.country}, id={self.id})"

h1 = Human("Alice", "USA", 1)
print(h1)  # Human(name=Alice, country=USA, id=1)


class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self.owner = owner        
        self.balance = balance

    def deposit(self, amount: float):
        self.balance += amount
        return self               # Advanced pattern: allows method chaining

    def summary(self) -> str:
        return f"{self.owner}: ${self.balance:.2f}"


acc1 = BankAccount("Alice", 100)
acc2 = BankAccount("Bob")         # Uses default balance=0.0

# Method chaining (because deposit returns `self`)
print(acc1.deposit(50).deposit(25).summary())  # Alice: $175.00




class Vehicle:
    wheels = 4
    model = ""

    def __init__(self, name, price):
        self.name = name
        self.price = price

    def summary(self) -> str:
        return f"{self.name} ({self.model}) - ${self.price:.2f}"

    def __str__(self):
        return f"{self.name} ({self.model}) - ${self.price:.2f}"

p1 = Vehicle("Car", 20000)
p1.wheels = 9

p2 = Vehicle("Bike", 1500)

print(p2.wheels)


p1.model = "Sedan"
print(p1)  # Car (Sedan) - $20000.00
print(p1.wheels)  