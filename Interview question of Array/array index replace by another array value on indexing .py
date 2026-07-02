# if one array index replace by another array value on indexing 
a = [2, 0, 1]
c = []
b = ["Volvo", "BMW", "Toyota"]

for index in a:
    c.append(b[index])

print("Result array:", c)
