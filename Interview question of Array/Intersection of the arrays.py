arr1 = [11, 1, 13, 21, 3, 7]
arr2 = [11, 13, 7, 1]

intersection = []

for element in arr1:
    if element in arr2 and element not in intersection:
        intersection.append(element)

print("Intersection of the arrays:", intersection)