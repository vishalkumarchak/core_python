rows = int(input("Enter number of rows: "))
for i in range(rows):
    print(" " * (rows - i - 1) + "*" * (2 * i + 1))


# # Function to print full pyramid patterns
# def full_pyramid(n):
#     for i in range(1, n + 1):
#         for j in range(n - i):
#             print(" ", end="")
        
#         # Print asterisks for the current row
#         for k in range(1, 2*i):
#             print("*", end="")
#         print()
   
# full_pyramid(5)