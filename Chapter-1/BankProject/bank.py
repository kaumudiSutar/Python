
# BANK MANAGEMENT SYSTEM

accounts = {}

def create_account():
    print("\n   CREATE BANK ACCOUNT     ")

    account_number = input("Enter Account Number: ")

    if account_number in accounts:
        print("Account already exists!")
        return

    name = input("Enter Account Holder Name: ")
    age = int(input("Enter Age: "))
    phone = input("Enter Phone Number: ")
    address = input("Enter Address: ")

    accounts[account_number] = {
        "name": name,
        "age": age,
        "phone": phone,
        "address": address,
        "balance": 0.0
    }

    print("\nAccount created successfully!")


def display_details():
    print("\n     ACCOUNT HOLDER DETAILS      ")

    account_number = input("Enter Account Number: ")

    if account_number in accounts:
        account = accounts[account_number]

        print("\nAccount Number :", account_number)
        print("Account Holder :", account["name"])
        print("Age            :", account["age"])
        print("Phone Number   :", account["phone"])
        print("Address        :", account["address"])
        print("Balance        : Rs.", account["balance"])
    else:
        print("Account not found!")


def deposit_money():
    print("\n     DEPOSIT MONEY       ")

    account_number = input("Enter Account Number: ")

    if account_number in accounts:
        amount = float(input("Enter Amount to Deposit: "))

        if amount > 0:
            accounts[account_number]["balance"] += amount
            print("Money deposited successfully!")
            print("Current Balance: Rs.",
                  accounts[account_number]["balance"])
        else:
            print("Please enter a valid amount!")
    else:
        print("Account not found!")


def withdraw_money():
    print("\n      WITHDRAW MONEY      ")

    account_number = input("Enter Account Number: ")

    if account_number in accounts:
        amount = float(input("Enter Amount to Withdraw: "))

        if amount <= 0:
            print("Please enter a valid amount!")

        elif amount > accounts[account_number]["balance"]:
            print("Insufficient balance!")

        else:
            accounts[account_number]["balance"] -= amount
            print("Money withdrawn successfully!")
            print("Remaining Balance: Rs.",
                  accounts[account_number]["balance"])
    else:
        print("Account not found!")


def check_balance():
    print("\n      CHECK BANK BALANCE      ")

    account_number = input("Enter Account Number: ")

    if account_number in accounts:
        print("Account Holder:",
              accounts[account_number]["name"])
        print("Available Balance: Rs.",
              accounts[account_number]["balance"])
    else:
        print("Account not found!")


# MAIN MENU

while True:

    print("\n********************************")
    print("       BANK MANAGEMENT SYSTEM")
    print("**********************************")
    print("1. Create Bank Account")
    print("2. Display Account Holder Details")
    print("3. Deposit Money")
    print("4. Withdraw Money")
    print("5. Check Bank Balance")
    print("6. Exit")
    print("**********************************")

    choice = input("Enter Your Choice (1-6): ")

    if choice == '1':
        create_account()

    elif choice == '2':
        display_details()

    elif choice == '3':
        deposit_money()

    elif choice == '4':
        withdraw_money()

    elif choice == '5':
        check_balance()

    elif choice == '6':
        print("\nThank you for using our Bank Management System!")
        print("Visit Again!")
        break

    else:
        print("Invalid choice! Please try again.")
