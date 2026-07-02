# w.r.p to creae a function inline that perform airthmetic function

# df = lambda n1, n2 : n1 + n2
# print(df(10,20))
# print(df)


# calc = lambda n1,n2 :(n1+n2, n1-n2, n1*n2, n1/n2)
# print(calc(20,30))



# calc = lambda n1,n2 :(n1+n2, n1-n2, n1*n2, n1/n2)
# add,sub,mult,div = calc(18,6)
# print(add,sub,mult,div)



# even = lambda n: n%2==0
# print(even(13))

# even = lambda n: f"{n} is Even" if n%2==0 else f"{n} is a Odd Number"
# print(even(13))


# df = lambda n :'Younger' if n<20  else 'Elder'  if n<40  else "Senior"  if n<60  else "Most Senior Citizen"
# print(df(80))




# # filter
# # filter(function, sequence)
# df=(11,22,33,44,55,66,77,88,12,33)
# n = list(filter(lambda n:n%2==0, df))
# print(n)



# df1 =['Mohan','Sham','Mohan','Ram','john']
# data = list(filter(lambda n : len(n)>3 , df1))
# print(data)



# n1 =[22,33,44,55,66,56]
# n2 = [11,22,33,45,77,99,12,34]
# calc = list(filter(lambda n: n%2==0, n1+n2))
# print(calc)




# map :-
# map(function, sequence)
# n1 =[22,33,44,55,66,56]
# n2 = [11,22,33,45,77,99,12,34]
# n2= list(map(lambda i:i*2 , n2))
# print(n2)



# df1 =['Mohan','Sham','Mohan','Ram','john']
# df1 = list(map(lambda n:'Mr ' +n + ' Prasad',df1 ))
# print(df1)





# reduce:-
# reduce(function_name, sequence)
df = [1,2,3,5,6,7,9]
from functools import reduce
df1 = reduce(lambda x,y:x+y,df)
print(df1)



df = [1,2,3,5,6,7,9]
df1 = reduce(lambda x,y: x*y,df)
print(df1)




