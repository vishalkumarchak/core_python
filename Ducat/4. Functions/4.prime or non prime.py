# W.r.p to create a function that check a number is prime/ non prime
# Prime Number Check Function

def is_prime(num):

    if num < 2:
        return f"{num} is not a prime number (Prime numbers start from 2)."

    for i in range(2, int(num ** 0.5) + 1):  # Check up to sqrt(num)
        if num % i == 0:
            return f"{num} is a non-prime (composite) number."
    
    return f"{num} is a prime number."

number = int(input("Enter a number to check: "))

# Call the function and print result
print(is_prime(number))
