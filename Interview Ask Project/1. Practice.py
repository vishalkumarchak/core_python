num = int(input("Enter a number: "))
digit_sum = 0
num_str = str(num)

for i in num_str:
    digit_sum += int(i) ** len(num_str)

if num == digit_sum:
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number") 