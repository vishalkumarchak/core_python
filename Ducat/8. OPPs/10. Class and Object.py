# Example of Class and Object in Python

class Person:
    # Constructor to initialize the object
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # Method to display details
    def display_details(self):
        print(f"Name: {self.name}, Age: {self.age}")

# Creating an object of the Person class
person1 = Person("Alice", 25)

# Accessing the method using the object
person1.display_details()