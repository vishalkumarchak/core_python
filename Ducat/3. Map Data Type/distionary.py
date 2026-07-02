# a = {
#     1011 : "Mohan", 
#     "Shyam" : 1012, 
#     1202 : 67+2j,
#     111 : [11,22,33]
#     }

# print(a)
# print(a[1011])
# print(a.keys())
# print(a.values())

# a.update({1012:"shyam",1013:"Rohan"})
# print(a)

# print(a.popitem())
# print (a)



emp_data= {"Emp_id":range(1011,1031),
           "Profile":{1011:{'Name':"kisan","Phone":6754536,"Add":"Sec-12","city":"gurgaon","Desg":"DBA"},
                      1012:{'Name':"Rohan","Phone":9876543,"Add":"Sec-20","city":"Noida","Desg":"DA"}},
           "Payment":{1011:{'GS':25600,'PF':1200,'SI':800},
                      1012:{'GS':55900,'PF':1800,'SI':1200}}}

print(emp_data['Profile'][1011]['Phone'])

print(emp_data["Payment"][1011]['GS']+emp_data["Payment"][1011]['PF']+emp_data["Payment"][1011]['SI']) 

emp_data['Profile'].update({1013:{'Name':"sohan","Phone":34876543,"Add":"Sec-120","city":"Noida","Desg":"S/w"}})
print(emp_data)