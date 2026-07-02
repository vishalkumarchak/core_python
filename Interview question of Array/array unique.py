arr = [2, 8, 4, 5, 1, 4,2,3]

unique_arr =[]
for i in arr:
    if i not in  unique_arr:
        unique_arr.append(i)
print('Array After removing duplicates:', unique_arr)
