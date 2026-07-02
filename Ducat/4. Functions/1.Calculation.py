# Function :- it is a block of code, that's have collection of code , that's built to perform specific operation.
# 1. user defined function
# 2. system/inbuilt function
# 3. Notes:- a. code reusability, b. Encapsulation


"""
def calc(n1, n2):
    add = n1 + n2
    print('Addition:', add)

n1 = int(input('Enter first number: '))
n2 = int(input('Enter second number: '))
# Call the function
calc(n1, n2)
print('Thanks & Regards !!!')
"""



def calc(n1, n2): 
    add = n1 + n2
    sub = n1 - n2
    mult = n1 * n2
    # Handle division by zero
    if n2 != 0:
        div = n1 / n2
    else:
        div = "Undefined (cannot divide by zero)"
    print(f"Addition = {add}")
    print(f"Subtraction = {sub}")
    print(f"Multiplication = {mult}")
    print(f"Division = {div}")

n1 = int(input('Enter first number: '))
n2 = int(input('Enter second number: '))

# Call the function
calc(n1, n2)
print("Thanks & Regards!")



"""
def calc(n1, n2):
    
    add = n1 + n2
    sub = n1 - n2
    mult = n1 * n2
    
    if n2 != 0:
        div = n1 / n2
    else:
        div = "Undefined (cannot divide by zero)"
    
    return add, sub, mult, div

n1 = float(input("Enter first number: "))
n2 = float(input("Enter second number: "))

# Call the function and store results
addition, subtraction, multiplication, division = calc(n1, n2)

print("\nResults:")
print(f"Addition = {addition}")
print(f"Subtraction = {subtraction}")
print(f"Multiplication = {multiplication}")
print(f"Division = {division}")

print("\nThanks & Regards!")
"""
























  

