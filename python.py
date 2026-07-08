Secret_pin = 1234
inputed_pin = int(input("Enter the 4 digit pin"))

if len(str(inputed_pin)) != 4:
    print("make sure to enter 4 digit number")
elif inputed_pin == str(inputed_pin):
    print("Make sure to enter numbers")
else:
    print("welcome")

chance = 3

while chance >= 1:
    inputed_pin = int(input("Enter the 4 digit pin"))
    if inputed_pin == Secret_pin and chance >= 1:
        current_money = 100
        print(f"Welcome, you currently have £{current_money} in your bank account")
        reply = input("would you like to withdraw, reply with either yes or no")
        if reply == "yes" or "Yes":
            withdraw = int(input("how much are you withdrawing"))
            money_if_spent = current_money - withdraw
            if money_if_spent < 1:
                print("you cannot withdraw, else you have to pay with an interest")
                break
            else:
                current_money = current_money - withdraw
                print(f"you can take {withdraw}, now you are left with {current_money} in your bank account")
        else:
            print("have a good day")

    elif chance < 1:
        print("you are locked out")
        break
    elif inputed_pin != Secret_pin:
        chance-=1
        print(f"wrong pin, try again, you have {chance} chance left")
        
    else:
        print("get out")