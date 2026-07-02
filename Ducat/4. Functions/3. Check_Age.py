def check_age(name, age):
    if age < 30:
        print(f'Dear {name}, you are younger.')
    elif 30 <= age < 50:
        print(f'Dear {name}, you are elder.')
    else:
        print(f'Dear {name}, you are senior.')

name = input('Enter your name: ')
age = int(input('Enter your age: '))
# Call the function
check_age(name, age)  