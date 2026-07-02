# File Handling:- 
# According to python, two type of file :----
#       Text file:- collection of statement like paragraph, sentences & words
#         Binary file:- collection of image, audio, video etc is a binary file.
# df = open('file_name', 'mode')





# df= open("officedoc.txt",'x')
# df.close()


# num= open('officedoc.txt','w')
# num.write("Myself Vishal, I have completed M.C.A from KNIT")
# num.close()


# num= open('officedoc.txt')
# data = num.read()
# print(data)
# num.close()


# num= open('officedoc.txt','w')
# num.write(input("Dear user write, more about yorself :- "))
# num.close()


# num= open('officedoc.txt')
# data = num.read()
# print(data)
# num.close()

# num= open('officedoc.txt','a')
# num.write(input("Dear user write, more about yorself :- "))
# num.close()


# num= open("officedoc.txt")
# data = num.read()
# print(data)
# num.close()



# with open('officedoc.txt','r+') as df:
#   print(df.read())
#   df.write(input("Dear user write, more about yorself :- "))


# with open('officedoc.txt') as df:
#   print(df.read())




# tell()
# seek()

# with open('doc.pdf','w+') as num:
#   num.write(input("Write more about yourself :- "))
#   print(num.tell())
#   num.seek(0)
#   print(num.tell())
#   print(num.read())



with open('doc.pdf','r+') as df:
  print(df.read())
  df.seek(4)
  df.write("Mohan")


with open('doc.pdf','r+') as df:
  print(df.read())
  
