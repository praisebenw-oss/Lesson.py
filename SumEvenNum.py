def sum_even_numbers(numbers):
    sum = 0
    for num in numbers:
        if num % 2 == 0:
            sum += num
    print(sum)

sum_even_numbers([2,4,6,8])