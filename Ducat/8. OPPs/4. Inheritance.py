class Animal:
    def __init__(self, name):
        self.name = name

    def make_sound(self):
        return "Some sound"

class Dog(Animal):  # Dog class inherits from Animal
    def make_sound(self):
        return "Bark"

class Cat(Animal):
    def make_sound(self):
        return "Meow"

# Creating objects
dog = Dog("Bruno")
cat = Cat("Kitty")

print(dog.name, "says:", dog.make_sound())
print(cat.name, "says:", cat.make_sound())
