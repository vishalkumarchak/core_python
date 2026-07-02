# Array with duplicates
arr = ['2', '4', '8', '5', '1', '7', '4', '9', '2', '3', '4', '1', '3']


# Array to store unique elements
unique_arr = []

for element in arr:
    if element not in unique_arr:
        unique_arr.append(element)

print("Array after removing duplicates:", unique_arr)
