str = input("Enter the String: ")
print(str[::-1])



num = int(input("Enter a number: "))
if (num % 2) == 0:
   print(f"{num} is Even")
else:
   print(f"{num} is Odd")


str = input("Enter the String: ")
rev_str = " "
for char in str:
    rev_str = char + rev_str
print(rev_str)