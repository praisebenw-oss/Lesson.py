secret_num = 7

while secret_num == 7:
    guess = int(input("Guess the number: "))
    if guess < secret_num:
        print("Too low!")
        continue
    elif guess > secret_num:
        print("Too high!")
        continue
    else:
        print("Correct! You guessed the number.")
        break
