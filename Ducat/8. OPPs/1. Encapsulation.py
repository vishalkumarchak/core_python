class Person:
    def __init__(self, name, age):
        self.__name = name  
        self.__age = age   

    # Getter for name
    def get_name(self):
        return self.__name

    # Setter for name
    def set_name(self, name):
        self.__name = name

    # Getter for age
    def get_age(self):
        return self.__age

    # Setter for age
    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Age must be positive!")

# Creating an object of the Person class
person = Person("John", 30)

# Accessing private attributes using getters
print("Name:", person.get_name())
print("Age:", person.get_age())

# Modifying private attributes using setters
person.set_name("Alice")
person.set_age(25)

print("Updated Name:", person.get_name())
print("Updated Age:", person.get_age())

# Attempting to set an invalid age
person.set_age(-5)