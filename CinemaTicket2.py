age = int(input("Age: "))
day = input("Day type (weekday/weekend): ")
price = 0

if age < 5:
    price += 0
elif age <= 12:
    if day == "weekday":
        price += 1500
    elif day == "weekend":
        price = 2000
elif age <= 59:
    if day == "weekday":
        price += 2500
    elif day == "weekend":
        price += 3500
elif age < 200:
    if day == "weekday":
        price += 500
    elif day == "weekend":
        price += 800
else:
    print("Too many attempts to live! Give up.")
print(f"Price: {price}")