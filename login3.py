correct_username = "admin"
correct_password = "1234"
name_attempts = 0
pass_attempts = 0
max_attempts = 4

while name_attempts < max_attempts:
    username = input("Enter username: ")
    name_attempts += 1
    if username == correct_username:
        while pass_attempts < max_attempts:
            password = input("Enter passwword: ")
            pass_attempts += 1
            if password == correct_password:
                print("Login successful!")
                break
            if pass_attempts == max_attempts:
                print("Account Locked!")
            else:
                print("Incorrect password. Try again")
        break
    if name_attempts == max_attempts:
        print("Account locked!")
    else:
        print("Incorrect username. Try again")