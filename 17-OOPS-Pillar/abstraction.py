from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass


class Car(Vehicle):
    def start(self):
        print("Car started")

    def stop(self):
        print("Car stopped")

class Bike(Vehicle):
    def start(self):
        print("Bike started")

    def stop(self):
        print("Bike stopped")

    def speed(self):
        print("Bike speed is 60 km/h")

class Aeroplane(Vehicle):
    def fly(self):
        print("Aeroplane flying")

class boat(Vehicle):
    pass

if __name__ == "__main__":
    car = Car()
    bike = Bike()

    car.start()
    car.stop()

    bike.start()
    bike.stop()
    bike.speed()

    # boat = boat()  # This will raise an error because boat does not implement abstract methods

    # aeroplane = Aeroplane() # This will raise an error because Aeroplane does not implement abstract methods

