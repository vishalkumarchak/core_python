n1 ={11,22,33,44,12,34}
n2 ={99,88,44,55,11,22}
n3 ={11,33,44,66,88,12}

print(n1.difference(n2))

print(n2.difference(n1))

print(n1.difference(n2.union(n3)))