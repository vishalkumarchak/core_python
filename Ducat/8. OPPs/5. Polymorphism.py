# Example of Polymorphism in Python

class Dog:
    def sound(self):
        return "Bark"

class Cat:
    def sound(self):
        return "Meow"

# Function demonstrating polymorphism
def animal_sound(animal):
    print(animal.sound())

# Creating objects
dog = Dog()
cat = Cat()

# Calling the function with different objects
animal_sound(dog)  # Output: Bark
animal_sound(cat)  # Output: Meow