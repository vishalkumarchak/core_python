class Bird:
    def fly(self):
        return "Birds can fly"

class Eagle(Bird):
    def fly(self):
        return "Eagle flies high"

class Penguin(Bird):
    def fly(self):
        return "Penguins cannot fly"

# Using polymorphism
birds = [Eagle(), Penguin()]

for bird in birds:
    print(bird.fly())
