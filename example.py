# numbers = [1, 2, 20, 22, 5, 40, 31, 17]
# for num in numbers:
#     if num % 2 == 0:
#        break
#     print(num)

# import NumPy as np

# prices = np.array([1200, 3500, 800, 2500])
# discounted = prices * 0.9
# print(discounted)

# import torch
# import torch.nn as nn

# model = nn.Linear(10, 1)

# def build_countdown(start):
#     countdown = []
#     for count in range(start, 0, -1):
#         countdown.append(count)
#     print(countdown)

# build_countdown(0)

# def bmi_report(weight, height):
#     bmi = weight / (height ** 2)
#     bmi = round(bmi, 1)
#     if bmi < 18.5:
#         category = "Underweight"
#     elif bmi < 25.0:
#         category = "Normal weight"
#     elif bmi < 30.0:
#         category = "Overweight"
#     else:
#         category = "Obese"
#     print(f"BMI: {bmi}, Category: {category}")


# bmi_report(93, 1.93)

# sentence = "Javascript is difficult but I love Java, Java is also a fave"

# words = sentence.split()
# new_words = []

# for word in words:
#     if word == "Java":
#         new_words.append(word.replace("Java", "Python"))
#     else:
#         new_words.append(word)

# result = " ".join(new_words)
# print(result)
# num = (7+5) - 2 * 6 / 3 + 3 ** 2
# print(num)

# cost_price = 50
# quantity = 3
# total = cost_price * quantity
# number = 0.856
# print(f"{number:.2%}")

import time
def prime(num):
    if num == 1:
        return "Is Prime"
    for fig in range(2, num // 2):
        if num % fig == 0:
            return "Not Prime"
    return "Is Prime"

start = time.time()
print(prime(10000000019))

end = time.time()
print(end - start)
        
