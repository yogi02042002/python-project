import calc as ca

USER_DICT = {
    "name" : "Yogesh",
    "pin" : 12345,
    "acc.no" : 1234567890,
    "balance" : 10000
}

def user_info():
    if USER_DICT and USER_DICT.get("acc.no"):
        return f'''
        Account number : {USER_DICT["acc.no"]},
        Account holder name : {USER_DICT["name"]},
        Account balance : {USER_DICT["balance"]}\n
        '''
    else:
        return "User information is not available....."

def check_balance():
    return USER_DICT["balance"]

def withdraw(amount, total_amount = USER_DICT["balance"]):
    total_amount = ca.withdraw(amount, total_amount)
    if total_amount is not False:
        USER_DICT["balance"] = total_amount
        return f' amount has been withdraw successfully, your total balance is:{total_amount}'
    else:
        return "Insufficiant balance , please check your balance..."
    
def deposit(amount, total_amount = USER_DICT["balance"]):
    total_amount = ca.deposit(amount,total_amount)
    USER_DICT["balance"] = total_amount
    return total_amount

def main():
    print("Welcome to the ATM........")
    print("-"*30)
    print()
    print("Please insert your card..")
    card_config = int(input("Please insert your card(press 1 to insert card)"))

    if card_config == 1:
        print("card has been inserted successfully....")
        pin = int(input("Enter your pin:"))

        if pin == USER_DICT["pin"]:
            print("Welcome Mr", USER_DICT["name"])
            print("your account info...\n",user_info())

            print("please select the option from below")
            option_1= input("do you want to deposit any amount?(yes/no)").lower()
            if option_1 == "yes" or option_1 == "y":
                d_amount=int(input("Enter the amount to deposit:"))
                print("amount has been deposited successfully,your total balnce is:",deposit(d_amount))

                choice_2 = input("Do you want to check your balance? (yes/no)").lower()
                if choice_2 == "yes" or choice_2 == "y":
                    print("your total balance is:",check_balance())

                choice_3 =input("do you want to withdraw any amount? (yes/no)").lower()
                if choice_3 == "yes" or choice_3 == "y":
                    w_amount = int(input("Enter the amount to withdraw:"))
                    print(withdraw(w_amount))

                    print("thank you for using ATM service, have a nice day...") 
                else:
                    print("invalid pin, please try again")
            else:
                print("please insert valid card...")

if __name__ == "__main__":
    main()
