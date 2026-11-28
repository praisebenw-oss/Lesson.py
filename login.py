username = "admin"
password = "admin"

def check_username():
    trials = 4
    while trials > 0:
        name = input("Enter Username: ")
        if name.upper() == username.upper():
            return True

        else:
            trials -= 1
            print(f"Incorrect username. You have {trials} attempts left")
    print("Account Locked.")
    return False 

def check_password():
    attempts = 4
    while attempts > 0:
        PWD = input("Enter Password: ")
        if PWD == password:
            return True

        else:
            attempts -= 1
            print(f"Incorrect password. You have {attempts} attempt left")
    print("Too many attempts. please GERROUT!")
    return False

if check_username():
        output = check_password()
        if output == True:
            print("Access granted. Welcome home!")

        else:
            print("You never tire, Blocked!")