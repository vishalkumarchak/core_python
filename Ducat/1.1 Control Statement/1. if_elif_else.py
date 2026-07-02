a=8

if a>=9 and a<=10:
  print(a," Lize b/w 10 to 20")
  print("This is Python Class")
  print("This is Block")

  print("This also if block")
print("Thanks and regards ")

# 
# n = 15
# if n<0:
#   print(n," is a -ve Number ")
#   print("This is if Block")

# else:
#   print(n," is a +ve Number")
#   print("This is else block")

# print("Thanks And Regards ")





# num = eval(input("Dear user, Enter a number to even odd check :- "))
# if num % 2 == 0:
#   print(f"{num} is a Even Number ")
# else:
#   print(f"{num} is a Odd Number")

# num = int(input("Enter a number: "))
# if (num % 2) == 0:
#   print(f"{num} is a even")
# else:
#   print(f"{num} is a odd")





num = eval(input("Dear user, Enter a number to even odd check :- "))
if num<0:
  if num % 2 == 0:
    if str(num) == str(num)[::-1]:
      print(f"{num} is a -ve Ploindromic Even Number ")
    else:
      print(f"{num} is a -ve Non-Ploindromic Even Number ")

  else:
    if str(num) == str(num)[::-1]:
      print(f"{num} is a -ve Ploindromic odd Number ")
    else:
      print(f"{num} is a -ve Non-Ploindromic odd Number ")

else:
  if num % 2 == 0:
    if str(num) == str(num)[::-1]:
      print(f"{num} is a +ve Ploindromic Even Number ")
    else:
      print(f"{num} is a +ve Non-Ploindromic Even Number ")

  else:
    if str(num) == str(num)[::-1]:
      print(f"{num} is a +ve Ploindromic odd Number ")
    else:
      print(f"{num} is a +ve Non-Ploindromic odd Number ")

print("Thanks And Regards ")










n=10

# 0-10 :- 0 to 10
# 10-20 :- 10 to 20
# 20-30 :- 20 to 30
# >30 :- Grater than 30

n = eval(input("Dear user, Enter a number  :- "))

if n>=0 and n<10:
  if n%2==0:
    print(f"{n} lize b/w 0 to 10 and it is Even number")
  else:
    print(f"{n} lize b/w 0 to 10 and it is Odd number")

elif n>=10 and n<20:
  if n%2==0:
    print(f"{n} lize b/w 10 to 20 and it is Even number")
  else:
    print(f"{n} lize b/w 10 to 20 and it is Odd number")

elif n>=20 and n<30:
  if n%2==0:
    print(f"{n} lize b/w 20 to 30 and it is Even number")
  else:
    print(f"{n} lize b/w 20 to 30 and it is Odd number")

else:
  if n%2==0:
    print(f"{n} Greater than 30 and it is Even number")
  else:
    print(f"{n} Greater than 30 and it is Odd number")

print("Thanks & Regards ")




n = eval(input("Dear user, Enter a number  :- "))
if n == int(str(n)[::-1]):
  print(n," is a Polindromic Number ")
else:
  print(n," is a Non-Polindromic Number ")