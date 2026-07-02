try:
    print("Dear user, Enter 5 Numbers :- ")
    df = []
    num = None  # Initialize num to avoid reference errors

    for i in range(5):
        num = int(input())
        if num % 2 == 0:
            df.append(num)
        else:
            raise ValueError(f"Odd number encountered: {num}")

except ValueError as e:
    print(f"Invalid Input or Error: {e}")       

else:
    print("Nice Job, you are really a Genius! \nYour Correct Answer:", df)

finally:
    print("Thanks & Regards 😊")
