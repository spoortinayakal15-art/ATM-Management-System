# ATM MANAGEMENT SYSTEM

balance = 5000
pin = "1234"
transactions = []

print("================================")
print("       ATM MANAGEMENT SYSTEM")
print("================================")

entered_pin = input("Enter your ATM PIN: ")

if entered_pin == pin:
    print("\nLogin Successful!")
else:
    print("\nInvalid PIN!")
    # ATM MANAGEMENT SYSTEM

balance = 5000
pin = "1234"
transactions = []

print("================================")
print("       ATM MANAGEMENT SYSTEM")
print("================================")

entered_pin = input("Enter your ATM PIN: ")

if entered_pin == pin:
    print("\nLogin Successful!")

    while True:
        print("\n========== ATM MENU ==========")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Mini Statement")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            print("Available Balance: Rs.", balance)

        elif choice == "2":
            amount = float(input("Enter deposit amount: "))
            if amount > 0:
                balance += amount
                transactions.append(f"Deposited: Rs. {amount}")
                print("Money deposited successfully!")
            else:
                print("Enter a valid amount!")

        elif choice == "3":
            amount = float(input("Enter withdrawal amount: "))
            if amount <= 0:
                print("Enter a valid amount!")
            elif amount <= balance:
                balance -= amount
                transactions.append(f"Withdrawn: Rs. {amount}")
                print("Please collect your cash.")
            else:
                print("Insufficient balance!")

        elif choice == "4":
            print("\n====== MINI STATEMENT ======")
            if not transactions:
                print("No transactions yet.")
            else:
                for item in transactions:
                    print(item)
            print("Current Balance: Rs.", balance)

        elif choice == "5":
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid choice!")

else:
    print("Invalid PIN! Access Denied.")
