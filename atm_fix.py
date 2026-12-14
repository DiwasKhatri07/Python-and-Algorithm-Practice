
import time

atm_cash = 10000
correct_pin = "1111"
transactions = []


def verify_pin():
    attempts = 0

    while attempts < 3:
        pin = input("Enter your PIN: ")

        if pin == correct_pin:
            print("Verifying PIN...")
            time.sleep(1)
            print("PIN verified successfully!")
            return True

        attempts += 1
        print("Incorrect PIN!")
        print(f"Attempts left: {3 - attempts}")

    print("Too many incorrect attempts. Access denied.")
    return False


def check_balance():
    print(f"\nCurrent Balance: Rs. {atm_cash}")


def deposit():
    global atm_cash

    try:
        amount = float(input("Enter amount to deposit: Rs. "))

        if amount <= 0:
            print("Invalid amount!")
            return

        atm_cash += amount
        transactions.append(f"Deposited: Rs. {amount}")

        print("Successfully deposited!")
        print(f"Current Balance: Rs. {atm_cash}")

    except ValueError:
        print("Please enter a valid number.")


def withdraw():
    global atm_cash

    try:
        amount = float(input("Enter amount to withdraw: Rs. "))

        if amount <= 0:
            print("Invalid amount!")
        elif amount > atm_cash:
            print("Insufficient funds!")
        else:
            atm_cash -= amount
            transactions.append(f"Withdrawn: Rs. {amount}")

            print("Successfully withdrawn!")
            print(f"Current Balance: Rs. {atm_cash}")

    except ValueError:
        print("Please enter a valid number.")


def transaction_history():
    print("\n--- Transaction History ---")

    if not transactions:
        print("No transactions yet.")
    else:
        for transaction in transactions:
            print(transaction)


def atm_menu():
    while True:
        print("\n===== MY ATM =====")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Transaction History")
        print("5. Exit")

        choice = input("\nChoose option: ")

        if choice == "1":
            check_balance()

        elif choice == "2":
            deposit()

        elif choice == "3":
            withdraw()

        elif choice == "4":
            transaction_history()

        elif choice == "5":
            print("Thank you for using our ATM!")
            break

        else:
            print("Invalid option! Try again.")


print("Welcome to Python ATM!")

if verify_pin():
    atm_menu()
else:
    print("ATM session terminated.")
