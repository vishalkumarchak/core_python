# Find whether an array is subset of another array
arr1 = [11, 1, 13, 21, 3, 7]
arr2 = [11, 13, 7, 1]

is_subset = True  

for i in arr2:
    if i not in arr1:
        is_subset = False
        break

if is_subset:
    print("arr2 is a subset of arr1")
else:
    print("arr2 is not a subset of arr1")