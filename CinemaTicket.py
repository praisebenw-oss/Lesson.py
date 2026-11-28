price = 0
age = int(input("Age: "))
day = input("Day type (weekday/weekend): ").lower()
if day == "weekday":
    if age < 5:
        print(f"Price: {price}")
    elif age > 4 and age < 13:
        price += 1500
        print(f"Price: {price}")
    elif age > 12 and age < 60:
        price += 2500
        print(f"Price: {price}")
    else:
        price += 1200
        print(f"Price: {price}")
else:
    if age < 5:
        print(f"Price: {price}")
    elif age > 4 and age < 13:
        price += 2000
        print(f"Price: {price}")
    elif age > 12 and age < 60:
        price += 3500
        print(f"Price: {price}")
    else:
        price += 1800
        print(f"Price: {price}")
