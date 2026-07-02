from abc import ABC, abstractmethod

# Abstract class
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass

# Concrete class
class Dog(Animal):
    def sound(self):
        return "Bark"

class Cat(Animal):
    def sound(self):
        return "Meow"

# Instantiate objects
dog = Dog()
cat = Cat()

print(f"Dog: {dog.sound()}")
print(f"Cat: {cat.sound()}")