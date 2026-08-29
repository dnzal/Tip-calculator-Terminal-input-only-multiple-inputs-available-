import time 

#choice takes a user input and asks what the user wants to do
choice = int(input("Press [1] if you want to give a tip, otherwise press [2] to pay your bill: "))
if choice == 1:
    tip_you_want_to_give_in_percentage = int(input("How much do you want to tip?: [1] for 10%, [2] for 20%, and [3] for 30%, and [4] for a custom tip: "))
    if tip_you_want_to_give_in_percentage == 1:
        bill_for_ten = float(input("Enter your bill here: "))
        ten_percent = bill_for_ten + (bill_for_ten * 0.10)       #<------------------------------- Calculates the tip based on float input value by user
        print("Your total is now", ten_percent)

        for wait in range(3):               #<------------------------------- Delays the print statement to simulate a payment process
            print("Processing payment, please wait")
            time.sleep(2)
        print("Payment of", ten_percent, "$", "has gone through, thank you for dining with us!")

    if tip_you_want_to_give_in_percentage == 2:
        bill_for_twenty = float(input("Enter your bill here: "))
        twenty_percent = bill_for_twenty + (bill_for_twenty * 0.20)

        for wait in range(3):
            print("Processing payment, please wait")
            time.sleep(2)
        print("Payment of", twenty_percent, "$", "has gone through, thank you for dining with us!")

    if tip_you_want_to_give_in_percentage == 3:
        bill_for_thirty = float(input("Enter your bill here: "))
        thirty_percent = bill_for_thirty + (bill_for_thirty * 0.30)

        for wait in range(3):
            print("Processing payment, please wait")
            time.sleep(2)
        print("Payment of", thirty_percent, "$", "has gone through, thank you for dining with us!")

    if tip_you_want_to_give_in_percentage == 4:
        bill_for_custom = float(input("Enter your bill here: "))
        custom_tip = float(input("Enter your custom tip in %: "))
        custom = bill_for_custom + (bill_for_custom * custom_tip)

        for wait in range(3):
            print("Processing payment, please wait")
            time.sleep(2)
        print("Payment of", custom, "$", "has gone through, thank you for dining with us!")

    
#choice == 2 executes if the user does not want to pay a tip
if choice == 2:
    bill_without_tip = float(input("Enter your bill: "))
    print("Your bill is", bill_without_tip)

    for wait in range(3):
        print("Processing payment, please wait")
        time.sleep(2)
    print("Payment of", bill_without_tip, "has gone through, thank you for dininig with us!")


#Made by Deniz Altun




    



    
    





