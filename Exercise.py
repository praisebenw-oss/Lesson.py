def add_num(*numbers):
    total = 0
    for num in numbers:
        total += num

    return total

print(add_num(1,3,5,7,9,11,13,15))