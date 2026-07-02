# Two array(or List) add without function 
a = [1, 2, 3, 4]
b = [1, 2, 3, 4]

result = []
for i in range(len(a)):
    result.append(a[i] + b[i])
print("Add array:", result)
