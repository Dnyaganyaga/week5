# Base Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"


# Inheritance (Smartphone inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage):
        super().__init__(brand, model)
        self.storage = storage

    def info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage"


# Polymorphism Example
class Animal:
    def move(self):
        pass


class Dog(Animal):
    def move(self):
        return "Running 🐕"


class Bird(Animal):
    def move(self):
        return "Flying 🐦"


# Create Objects
phone = Smartphone("Samsung", "Galaxy S23", 256)
dog = Dog()
bird = Bird()

# Output
print(phone.info())     # Smartphone details
print(dog.move())       # Dog's move
print(bird.move())      # Bird's move
