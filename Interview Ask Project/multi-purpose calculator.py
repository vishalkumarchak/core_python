"""Ye menu-driven multi-purpose calculator hai jisme basic, scientific, BMI, EMI, GST, 
currency converter aur binary conversion features ek hi program me implement kiye gaye hain."""

import math

while True:
    print("\n===== MULTI PURPOSE CALCULATOR =====")
    print("1. Basic Calculator")
    print("2. Scientific Calculator")
    print("3. BMI Calculator")
    print("4. EMI Calculator")
    print("5. GST Calculator")
    print("6. Currency Converter")
    print("7. Binary Converter")
    print("8. Exit")

    choice = input("Enter your choice: ")

    # 1. Basic Calculator
    if choice == "1":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        op = input("Enter operator (+,-,*,/): ")

        if op == "+":
            print("Result =", num1 + num2)

        elif op == "-":
            print("Result =", num1 - num2)

        elif op == "*":
            print("Result =", num1 * num2)

        elif op == "/":
            print("Result =", num1 / num2)

        else:
            print("Invalid Operator")

    # 2. Scientific Calculator
    elif choice == "2":
        num = float(input("Enter number: "))

        print("1. Square Root")
        print("2. Power")
        print("3. Sin")
        print("4. Cos")

        sci = input("Choose operation: ")

        if sci == "1":
            print("Square Root =", math.sqrt(num))

        elif sci == "2":
            power = float(input("Enter power: "))
            print("Result =", math.pow(num, power))

        elif sci == "3":
            print("Sin =", math.sin(num))

        elif sci == "4":
            print("Cos =", math.cos(num))

    # 3. BMI Calculator
    elif choice == "3":
        weight = float(input("Enter weight in kg: "))
        height = float(input("Enter height in meter: "))

        bmi = weight / (height ** 2)

        print("BMI =", round(bmi, 2))

    # 4. EMI Calculator
    elif choice == "4":
        p = float(input("Enter loan amount: "))
        r = float(input("Enter monthly interest rate: "))
        n = int(input("Enter number of months: "))

        emi = (p * r * (1 + r) ** n) / ((1 + r) ** n - 1)

        print("EMI =", round(emi, 2))

    # 5. GST Calculator
    elif choice == "5":
        amount = float(input("Enter amount: "))
        gst = float(input("Enter GST %: "))

        total = amount + (amount * gst / 100)

        print("Total Amount =", total)

    # 6. Currency Converter
    elif choice == "6":
        inr = float(input("Enter INR amount: "))

        usd = inr / 83

        print("USD =", round(usd, 2))

    # 7. Binary Converter
    elif choice == "7":
        num = int(input("Enter decimal number: "))

        print("Binary =", bin(num))

    # 8. Exit
    elif choice == "8":
        print("Calculator Closed")
        break

    else:
        print("Invalid Choice")