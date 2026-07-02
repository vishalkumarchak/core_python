# Method Overriding
# When a child class provides a specific implementation of a method already present in the parent class.

class Parent:
    def show(self):
        print("This is Parent class")

class Child(Parent):
    def show(self):
        print("This is Child class")  # Overriding method

obj = Child()
obj.show()  # Output: This is Child class
