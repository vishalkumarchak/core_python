
try:
    num1 = int(input("Dear User, Enter a Number: "))
    num2 = int(input("Dear User, Enter a Number: "))

    # Ensure num2 is not zero before performing division
    if num2 == 0:
        raise ZeroDivisionError

    # Calculations
    add = num1 + num2
    sub = num1 - num2
    mult = num1 * num2
    div = num1 / num2

except ValueError:
    print("Invalid Input, Please Enter a Valid Number.")    

except ZeroDivisionError:
    print("\nAddition =", num1 + num2)
    print("Subtraction =", num1 - num2)
    print("Multiplication =", num1 * num2)
    print("\nDivision by zero is not possible. Please enter a value greater than zero.")

except Exception as e:
    print("Something went wrong, Please Try Again. Error:", e)

else:
    print(f"Addition = {add}, Subtraction = {sub}, Multiplication = {mult}, Division = {div}")

finally:
    print("Thanks & Regards 🙏 😊")






