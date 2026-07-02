
# Method Overloading (Not directly supported in Python)
# Python does not support method overloading (same method name with different parameters). However, we can use default arguments or *args.

class MathOperations:
    def add(self, a, b, c=0):
        return a + b + c  # Handling different argument counts

math_obj = MathOperations()
print(math_obj.add(2, 3))       # Output: 5
print(math_obj.add(2, 3, 4))    # Output: 9
