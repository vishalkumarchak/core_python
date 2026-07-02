"""Types of Arguments:-
   1. formal Arguments
   2. Actual Arguments

 1. positional Arguments
 2. Default Arguments
 3. keyword Arguments
 4. Variable length Arguments
 5.keyword  Variable length Arguments """




def grocery(item,price):
  print(f"Item = {item} Price = {price} ")

# Keyword Arguments
grocery(item='Milk', price=45)
grocery(price=40,item="Sugar") 


# Default Arguments
def grocery(item,price=49):
  print(f"Item = {item} Price = {price} ")

grocery("KitKat")
grocery(item="KitKat")
grocery(price=45,item="Rice")






# Variable length Arguments
def calc(*num):
  price=0
  for i in num:
    price += i
  print("Total Payable Ammount =",price)

calc(12,33,90,40)
calc(12,33,90,40,45,66,77)




# keyword  Variable length Arguments
def show(**num):
    res = 0
    c = 1
    print("\n**** Welcome to Sneha Grocery Store ****\n")
    
    for item, price in num.items():
        gst = round(price * 0.05, 2)  # 5% GST
        total_price = price + gst
        print(f"{c}. Item: {item:<15} Price: ₹{price:<7} GST: ₹{gst:<5} Total: ₹{total_price}")
        
        res += total_price
        c += 1
    
    print("\n----------------------------------")
    print(f"Total Payable Amount: ₹{round(res, 2)} only")
    print("\n********** Thanks & Regards 🙏 **********\n")

# Example Usage
show(Rice=100, Sugar=50, Milk=45, Oil=150)
