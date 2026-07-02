
# - (4 + 1) = -5
n1 = 4
print(~ n1)


# - (-5 + 1) = 4
n=-5
print(~ n)

# convert to binary number
print(bin(5))




num1=8
num2=9

print(num1 | num2)



# << :- bitwise left shift operator
x=9
print(x<<3)


# >> :- Right Shift
x2 = 9
print(x2 >> 4)


# x-or :- 1 ^ 1 =0
print(4 ^ 8)


# is
x = 9
y = 9
print(x is  y)



"""Explanation:
Creates a list [1, 3, 4, 5] in memory.
y2 = y1

This makes y2 reference the same list as y1. No new list is created; both y1 and y2 share the same memory address.
y3 = y1[:]

y1[:] creates a new copy (shallow copy) of y1.
y3 now points to a new list with the same values but at a different memory address.
print(id(y1))

Prints the memory address of y1."""

y1 = [1, 3, 4, 5]  # Creating a list
y2 = y1            # y2 points to the same list as y1 (same memory address)
y3 = y1[:]         # y3 is a new list (a copy of y1)


print(id(y1))  # Prints the memory address of y1
print(id(y2))  # Prints the memory address of y2
print(id(y3))  # Prints the memory address of y3
