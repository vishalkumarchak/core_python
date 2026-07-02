arr = [40, 7, 5, 17, 50, 4]

# Find maximum and minimum using built-in functions
max_value = max(arr)
min_value = min(arr)

print("Maximum value:", max_value)
print("Minimum value:", min_value)



# Find maximum and minimum using for loop
arr = [40, 7, 5, 17, 50, 4]

max = arr[0]
min = arr[0]

for num in arr:
    if num > max:
        max = num
    elif num < min:
        min = num

print("Maximum value:", max)
print("Minimum value:", min)
