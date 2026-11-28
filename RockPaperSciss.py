import random
play = True
choices = {1: "Rock", 2: "Paper", 3: "Scissors"}
while play:
    try:
        player_choice = int(input("********Welcome to R.P.S*********\n \n Enter Your choice:\n 1 - Rock\n 2 - Paper\n 3 - Scissors\n 0 - Quit\n Choose 0-3: "))
        if player_choice == 0:
            print("Thanks for playing! Goodbye!")
            play = False
        if player_choice < 0 or player_choice > 3:
            print(f"Invalid Choice: {player_choice}")
            print("Please choose 1, 2, or 3.\n")
            continue
    except ValueError:
            print("Invalid, Choose Numbers Only")
            continue
    computer_choice = random.randint(1, 3)
    print(f"\nYou chose: {choices[player_choice]}")
    print(f"Computer chose: {choices[computer_choice]}\n")

    if player_choice == 1 and computer_choice == 3:
        print("You win, Rock Beats Scissors! 🎉")
    elif player_choice == 2 and computer_choice == 1:
        print("You win, Paper beats Rock! 🎉")
    elif player_choice == 3 and computer_choice == 2:
        print("You win, Scissors beats Paper! 🎉")
    elif player_choice == 3 and computer_choice == 1:
        print("Computer wins, Rock Beats Scissors! 💻")
    elif player_choice == 2 and computer_choice == 3:
        print("Computer wins, Scissors beats Paper! 💻")
    elif player_choice == 1 and computer_choice == 2:
        print("Computer wins, Paper Beats Rock! 💻")
    elif player_choice == computer_choice:
        print("Draw, No point gained! 🤝")
    else:
        print("Something went wrong!\n")
    repeat = int(input("Play again?\n 1 - Yes \n 2 - No: "))
    try:
        if repeat == 2:
            print("Thanks for Playing! Goodbye")
            play = False
        elif repeat == 1:
            continue
        else:
            print("Invalid Input")
            continue
    except ValueError:
        print("Invalid Input, chose only numbers 1 or 2")