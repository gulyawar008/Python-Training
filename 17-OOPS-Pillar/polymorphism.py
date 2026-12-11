# Built-in Function Polymorphism
print(len("Hello"))          # 5 (counts characters in a string)
print(len([1, 2, 3]))        # 3 (counts items in a list)
print(len({"a": 1, "b": 2})) # 2 (counts key-value pairs in a dict)


# 2. Operator Polymorphism (Operator Overloading)
print(5 + 10)             # 15 (adds integers)
print("Hello " + "World") # "Hello World" (concatenates strings)
print([1, 2] + [3, 4])    # [1, 2, 3, 4] (merges lists)

#3. Two ways to class polymorphism: Duck Typing and inheritance


class PDFReport:
    def render(self) -> str:
        return "Rendering PDF bytes..."

class HTMLReport:
    def render(self) -> str:
        return "<html>Report</html>"

def publish(report) -> None:
    # Works for ANY object with a .render() method!
    print(report.render())

publish(PDFReport())   # Rendering PDF bytes...
publish(HTMLReport())  # <html>Report</html>




from abc import ABC, abstractmethod


class Shape(ABC):
    @abstractmethod
    def area(self) -> float:
        pass

class Circle(Shape):
    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return 3.14 * self.radius * self.radius

class Square(Shape):
    def __init__(self, side: float):
        self.side = side

    def area(self) -> float:
        return self.side * self.side

class Triangle(Shape):
    def __init__(self, base: float, height: float):
        self.base = base
        self.height = height

    def area(self) -> float:
        return 0.5 * self.base * self.height

class Pizza(Circle):
    def __init__(self, toppings, radius):
        super().__init__(radius)
        self.toppings = toppings
        

    def describe(self) -> str:
        return f"Pizza with toppings: {', '.join(self.toppings)}"

# Example usage
shapes = [Circle(5), Square(4), Triangle(3, 6), Pizza(["cheese", "pepperoni"], 12)]
for shape in shapes:
    print(f"Area: {shape.area()}")

# pizza has 3 forms - shape, circle, pizza itself




#******Duck Typing***************

class Animal:
    alive = True

class Dog(Animal):
    def speak(self) -> str:
        print("Woof!")

class Cat(Animal):
    def speak(self) -> str:
        print("Meow!")

class Car:
    alive = False
    def speak(self) -> str:
        print("honk!")


animals = [Dog(), Cat(), Car()]

for animal in animals:
    animal.speak()
    print(animal.alive)