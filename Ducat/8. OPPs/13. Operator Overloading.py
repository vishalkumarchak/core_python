# Operator Overloading
# Python allows overloading operators using special methods (__add__, __sub__, etc.).

class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Point(self.x + other.x, self.y + other.y)  # Overloading `+`

p1 = Point(2, 3)
p2 = Point(4, 5)
result = p1 + p2  # Equivalent to p1.__add__(p2)

print(f"Result: ({result.x}, {result.y})")  # Output: (6, 8)
