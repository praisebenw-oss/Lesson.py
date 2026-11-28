def find_max(numbers):
    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest

#print(find_max([-1, -9, 0, 5, 2, 15, 10, 40]))
print(find_max([100, -1, 0, 35, 250, 100, 500]))