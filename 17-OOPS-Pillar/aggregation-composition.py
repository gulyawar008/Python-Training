#************************Aggregation**************************************

class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

lib = Library("The Great South Indian Library")
b1 = Book("1984", "George Orwell")
b2 = Book("To Kill a Mockingbird", "Harper Lee")
lib.add_book(b1)
lib.add_book(b2)

for book in lib.books:
    print(book.title, "by", book.author)

print("Library Name:", lib.name)



#*******************Composition**************************************

class Engine:
    def __init__(self, horsepower):
        self.horsepower = horsepower

class Wheel:
    def __init__(self, size):
        self.size = size

class Car:
    def __init__(self, make, model, horse_power, wheel_size):
        self.model = model
        self.engine = Engine(horse_power)
        self.wheel = [Wheel(wheel_size) for _ in range(4)]

    def display_car(self):
        print("Car Model:", self.model)
        print("Engine Horsepower:", self.engine.horsepower)
        print("Wheel Sizes:", [wheel.size for wheel in self.wheel])

c = Car("Ford", "Mustang", 300, 18)
c.display_car()

car2 = Car("Tesla", "Model S", 670, 19)
car2.display_car()