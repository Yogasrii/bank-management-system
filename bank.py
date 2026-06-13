accounts = {}

while True:
    print("\n===== Bank Management System =====")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. View All Accounts")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        acc_no = input("Enter Account Number: ")
        name = input("Enter Account Holder Name: ")
        balance = float(input("Enter Initial Deposit: "))

        accounts[acc_no] = {
            "name": name,
            "balance": balance
        }

        print("Account Created Successfully!")

    elif choice == "2":
        acc_no = input("Enter Account Number: ")

        if acc_no in accounts:
            amount = float(input("Enter Deposit Amount: "))
            accounts[acc_no]["balance"] += amount
            print("Amount Deposited Successfully!")
        else:
            print("Account Not Found!")

    elif choice == "3":
        acc_no = input("Enter Account Number: ")

        if acc_no in accounts:
            amount = float(input("Enter Withdrawal Amount: "))

            if amount <= accounts[acc_no]["balance"]:
                accounts[acc_no]["balance"] -= amount
                print("Withdrawal Successful!")
            else:
                print("Insufficient Balance!")
        else:
            print("Account Not Found!")

    elif choice == "4":
        acc_no = input("Enter Account Number: ")

        if acc_no in accounts:
            print("\nAccount Holder:", accounts[acc_no]["name"])
            print("Balance: ₹", accounts[acc_no]["balance"])
        else:
            print("Account Not Found!")

    elif choice == "5":
        if accounts:
            print("\n===== Account Details =====")
            for acc_no, details in accounts.items():
                print("Account No:", acc_no)
                print("Name:", details["name"])
                print("Balance: ₹", details["balance"])
                print("-" * 30)
        else:
            print("No Accounts Available!")

    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")
