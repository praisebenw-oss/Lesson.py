principal = int(input("Principal: "))
rate = float(input("Rate: "))
time = float(input("Time: "))

interest = (principal * rate *time) / 100
print(f"Interest: {interest}")