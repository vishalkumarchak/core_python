# array sort without using predefine function
# Sorted array  without using predefine function
arr = [40, 7, 5, 17, 50, 4]

# Bubble Sort algorithm to sort the array
for i in range(len(arr)):
    for j in range(0, len(arr) - i - 1):
        if arr[j] > arr[j + 1]:
            # Swap if the current element is greater than the next element
            arr[j], arr[j + 1] = arr[j + 1], arr[j]

print("Sorted array:", arr)


# ascending order array
arr = [4, 5, 7, 5, 7, 9, 8]

# Implementing Bubble Sort
for i in range(len(arr)):
    for j in range(0, len(arr) - i - 1):
        if arr[j] > arr[j + 1]:
            # Swap elements if they are in the wrong order
            arr[j], arr[j + 1] = arr[j + 1], arr[j]
     
    unique_arr = []
    for element in arr:
       if element not in unique_arr:
        unique_arr.append(element)

print("Array after removing duplicates:", unique_arr)
     

