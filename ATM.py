#ATM Entry Simulation Attempt

#Pretend Database
pin = 2468
acct_bal = 1_000_000
acct_no = 1234567890
err_msg = "Incorrect Pin!"
err_msg_ii = "Too Many Attempts. Card Blocked!"
farewell = "Thank You for Banking With Us. See you Soon!"

#Pin Checker/Entry
trials = 3
access_granted = False

while trials > 0:
    try:
        enter_pin = int(input("Enter Card Pin: "))
        if enter_pin == pin:
            access_granted = True
            break

        else:
            trials -= 1
            print(f"{err_msg} You have {trials} attempts left!")
    except:
        print("Invalid Input! Enter Numbers Only")
        continue
    else:
        print(err_msg_ii)
 
if access_granted:
    while True:
        print("\n***** WELCOME DEAR CUSTOMER! *****\n Please Select Option:\n 1. Withdraw\n 2. Check Balance\n 3. Deposit\n 4. Transfer\n 5. Exit\n")
        choice = int(input("Enter Option (1 - 5): "))
        if choice == 1:
            witd_amount = float(input("Enter Amount to Withdraw: $"))
            if witd_amount <= 0:
                print("Invalid Amount!")
                continue
            elif witd_amount > acct_bal :
                print("Insufficient Funds!")
                continue
            else:
                acct_bal = acct_bal - witd_amount
                print(f"Withdrawal Successful. New Balance: ${acct_bal}")

        elif choice == 2:
            print(f"Your Balance is ${acct_bal}")

        elif choice == 3:
            dep_amount = float(input("Enter Deposit: $"))
            if dep_amount <= 0:
                print("Invalid Amount!")
                continue
            else:
                acct_bal = acct_bal + dep_amount
                print(f"Deposit successful. New Balance: ${acct_bal}")

        elif choice == 4:
            recepient_acct = int(input("Enter Recepient Account: "))         
            trf_amount = float(input("Enter Amount to Transfer: $"))
            if trf_amount <= 0:
                print("Invalid Amount")
            elif trf_amount > acct_bal:
                print("Insufficient Funds!")
            else:
                acct_bal = acct_bal - trf_amount
                print(f"Transfer Successful. New Balance: ${acct_bal}")

        elif choice == 5:
            access_granted = False
            print(farewell)
            break
        else:
            print("Invalid Option. Please choose between 1 and 5")

        repeat = int(input("\nWould you like to perform another transaction? (1. Yes, 2. No): "))
        if repeat != 1 :
            print(f"\n{farewell}\n")
            break