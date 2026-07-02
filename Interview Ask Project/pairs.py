numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
target = 10

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(f"Pair: ({numbers[i]}, {numbers[j]})")