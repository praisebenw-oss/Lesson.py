# # Counts 0, 1, 2, 3, 4
# for i in range(5):
#     print(f"Index: {i}")

# # Counts down 10, 8, 6 (starts at 10, stops before 5, steps by -2)
# for i in range(10, 15, -2):
#     print(f"Countdown: {i}")


names = ["Precious", "Alex", "Boma"]
scores = [95, 88, 92]

# enumerate(): track index and item together
for idx, name in enumerate(names, start=1):
    print(f"{idx}. {name}")

# zip(): iterate through two parallel lists simultaneously
for name, score in zip(names, scores):
    print(f"{name} scored {score}/100")