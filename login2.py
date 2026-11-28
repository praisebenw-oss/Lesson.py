correct_username = "admin" 
correct_password = "1234"
max_trials = 4
user = False

trials = 0
while trials < max_trials:
    username = input("Enter username: ")
    if username == correct_username:
        user = True
        break
    trials += 1
    if trials < max_trials:
        print("Incorrect username. Try again.")
    else:
        print("Account locked.")

if user:
    attempts = 0
    while attempts < max_trials:
        password = input("Enter password: ")
        if password == correct_password:
            print("Login successful!")
            break
        attempts += 1
        if attempts < max_trials:
            print("Incorrect password. Try again.")
        else:
            print("Account locked.")