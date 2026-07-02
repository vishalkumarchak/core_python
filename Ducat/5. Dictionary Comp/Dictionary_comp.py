# df = { i:i**2 for i in range(1, 11)}
# print(df)



# emp_id = {1011:[11,22,33,44,55],1012:[55,66,77,19,10],1013:[33,44,55,12,34,90],1014:[44,67,89,90,12]}

# sum_dict = {key: sum(values) for key, values in emp_id.items()}
# print(sum_dict)


# emp_id = {
#     1011: [11, 22, 33, 44, 55],
#     1012: [55, 66, 77, 19, 10],
#     1013: [33, 44, 55, 12, 34, 90],
#     1014: [44, 67, 89, 90, 12]
# }

# even_odd_dict = {
#     key: {
#         "even": [num for num in values if num % 2 == 0],
#         "odd": [num for num in values if num % 2 != 0]
#     }
#     for key, values in emp_id.items()
# }
# print(even_odd_dict)


# even_dict = {key: [num for num in values if num % 2 == 0] for key, values in emp_id.items()}
# print(even_dict)


# odd_dict = {key: [num for num in values if num % 2 != 0] for key, values in emp_id.items()}
# print(odd_dict)


# data = {1011:{'Sal':52000,'Age':35} , 1012: {'Sal':65000,'Age':55},1013:{'Sal':75000,'Age':60},1014:{'Sal':28000,'Age':25}}




n1 = [11, 22, 33, 44, 55, 66]
n2 = ['Mohan', 'Ram', 'Syam', 'Kishan', 'Madhav']
n3 = [20000, 23000, 34000, 28000, 25000]

employee_dict = {emp_id: (name, salary) for emp_id, name, salary in zip(n1, n2, n3)}
print(employee_dict)
