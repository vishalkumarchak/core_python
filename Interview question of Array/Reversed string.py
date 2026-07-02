# string Reverse
str = "NIRMAL"
# Reverse the string using slicing
reverse_str = str[::-1]
print("Reversed string:", reverse_str)

# Reversed string without using function
str = "NIRMAL"
reverse_str = ""
for char in str:
    reverse_str = char + reverse_str

print("Reversed string:", reverse_str)