# Original string
str = "H2EL9L3OWO8RLD"

numbers = ""
characters = ""

for i in str:
    if '0' <= i <= '9':  
        numbers += i
    else:  
        characters += i

print("Numbers:", numbers)
print("Characters:", characters)
