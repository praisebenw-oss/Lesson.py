import random

secret_num = "7"
play_again = True

#while loop that runs until the user gets the correct number
while play_again:
    guess = input("Guess the number: ")

    if not guess.isdigit():
        print("Invalid input! Numbers only.")
        continue

    if int(guess) > int(secret_num):
        print("Too High!")
        continue
    elif int(guess) < int(secret_num):
        print("Too Low!")
        continue
    else:
        print("Correct! You guessed the number.")

        retry = (input("Do you want to play again? (1. Yes, 2. No): "))
        if retry == "1":
            secret_num = str(random.randint(1, 100))
            continue
        elif retry == "2":
            print("\nThank you for playing! See you soon.")
            play_again = False
        else:
            print("Invalid input! Choose 1 or 2.")
