# Smart Console Banking System

balance = 32000
pin = "1104"
attempts = 0
transactions = []
print("<------ Welcome to Smart Banking System ------>")
# PIN Authentication
while attempts < 3:
    entered_pin = input("Enter your PIN: ")
    if entered_pin == pin:
        print("Login Successful ✅")
        break
    else:
        attempts += 1
        print("Wrong PIN ❌ Attempts left:", 3 - attempts)
if attempts == 3:
    print("Account Blocked 🚫")
else:
    # Main Menu
    while True:
        print("\n<===== Main Menu =====>")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transaction History")
        print("5. Exit")
        choice = input("Select option: ")
        print("<-------------------->")
        # Check Balance
        if choice == "1":
            print("Your Balance is:", balance)
        # Deposit
        elif choice == "2":
            amount = float(input("Enter amount to deposit: "))
            balance += amount
            transactions.append(f"Deposited: {amount}")
            print("Amount Deposited Successfully ✅")
        # Withdraw
        elif choice == "3":
            amount = float(input("Enter amount to withdraw: "))
            if amount <= balance:
                balance -= amount
                transactions.append(f"Withdrawn: {amount}")
                print("Amount Withdrawn Successfully ✅")
            else:
                print("Insufficient Balance ❌")
        # Transaction History
        elif choice == "4":
            print("Transaction History:")
            if len(transactions) == 0:
                print("No Transactions Yet")
            else:
                for t in transactions:
                    print("-", t)
        # Exit
        elif choice == "5":
            print("Thank you for using our Banking System 💙")
            break
        else:
            print("Invalid Option ❌")