# Example of Inheritance in Python

# Base class
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        return f"{self.name} makes a sound."

# Derived class
class Dog(Animal):
    def speak(self):
        return f"{self.name} barks."

# Derived class
class Cat(Animal):
    def speak(self):
        return f"{self.name} meows."

# Create objects
dog = Dog("Buddy")
cat = Cat("Kitty")

# Call methods
print(dog.speak())  # Output: Buddy barks.
print(cat.speak())  # Output: Kitty meows.