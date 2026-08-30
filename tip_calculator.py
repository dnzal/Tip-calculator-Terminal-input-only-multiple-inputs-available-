import time

# choice takes a user input and asks what the user wants to do
choice = int(input("Press [1] if you want to give a tip, otherwise press [2] to pay your bill: "))

if choice == 1:
    tip_you_want_to_give_in_percentage = int(
        input("How much do you want to tip?: [1] for 10%, [2] for 20%, and [3] for 30%, and [4] for a custom tip: ")
    )

    if tip_you_want_to_give_in_percentage == 1:
        bill_for_ten = float(input("Enter your bill here: "))
        total = bill_for_ten + (bill_for_ten * 0.10)

    elif tip_you_want_to_give_in_percentage == 2:
        bill_for_twenty = float(input("Enter your bill here: "))
        total = bill_for_twenty + (bill_for_twenty * 0.20)

    elif tip_you_want_to_give_in_percentage == 3:
        bill_for_thirty = float(input("Enter your bill here: "))
        total = bill_for_thirty + (bill_for_thirty * 0.30)

    elif tip_you_want_to_give_in_percentage == 4:
        bill_for_custom = float(input("Enter your bill here: "))
        custom_tip = float(input("Enter your custom tip in %: "))
        total = bill_for_custom + (bill_for_custom * custom_tip)

    else:
        print("Invalid tip choice. Please try again.")
        exit()

    print("Your total is now", total)

    while True:
        try:
            choice_payment = int(input("Press [1] to pay or [2] to cancel: "))
            if choice_payment in (1, 2):
                break
            print("Invalid choice. Please use [1] or [2] only.")
        except ValueError:
            print("Please enter a number only.")

    if choice_payment == 1:
        for wait in range(3):
            print("Processing payment, please wait")
            time.sleep(2)
        print("Payment of", total, "$", "has gone through, thank you for dining with us!")
    elif choice_payment == 2:
        for wait in range(3):
            print("Canceling payment, please wait")
            time.sleep(2)
        print("Payment cancelled.")

# choice == 2 executes if the user does not want to pay a tip
if choice == 2:
    bill_without_tip = float(input("Enter your bill: "))
    print("Your bill is", bill_without_tip)

    while True:
        try:
            choice_payment = int(input("Press [1] to pay or [2] to cancel: "))
            if choice_payment in (1, 2):
                break
            print("Invalid choice. Please use [1] or [2] only.")
        except ValueError:
            print("Please enter a number only.")

    if choice_payment == 1:
        for wait in range(3):
            print("Processing payment, please wait")
            time.sleep(2)
        print("Payment of", bill_without_tip, "has gone through, thank you for dining with us!")
    elif choice_payment == 2:
        for wait in range(3):
            print("Canceling payment, please wait")
            time.sleep(2)
        print("Payment cancelled.")

# Made by Deniz Altun




    



    
    




