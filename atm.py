'''
Game #6: ATM Banking Simulator
ATM Simulator
Medium

Your mission: Create a simple ATM simulator using Python.

Requirements:
1. Start with a balance of Rs. 10,000.
2. Display an ATM menu.
3. Allow users to check their balance.
4. Allow users to deposit money.
5. Allow users to withdraw money.
6. Don't allow withdrawals greater than the balance.
7. Don't allow negative deposits or withdrawals.
8. Add an exit option.

Example output:
===== MY ATM =====
1. Check Balance
2. Deposit
3. Withdraw
4. Exit

Choose option: 2
Enter amount: 2000

Successfully deposited!
Current Balance: Rs. 12000


Bonus challenges:
- Add a PIN verification system.
- Allow only 3 incorrect PIN attempts.
- Display transaction history.
- Use functions for each operation.

Concepts you'll practice
- while loops
- if-elif-else
- Functions
- Variables
- Lists
- Input validation
Difficulty progression: Easy → Medium → Hard.

Try building it yourself without copying code. Send me your solution, and I'll rate it out of 10.

'''
import time 
atm_cash = 0
pin = "1111"
def atm_ui(incorrect_attempts =0):
    pin = int(input("Enter your PIN: "))
    if pin == 1111:
        print("Verifying PIN...")
        time.sleep(3)
        print("PIN verified successfully!")
        atm_menu()
    if pin != 1111:
        print("Incorrect PIN. Please try again.")
        print(f"Attempts left: {incorrect_attempts}")
        atm_ui(incorrect_attempts)
    incorrect_attempts += 1
    if incorrect_attempts >= 3:
        print("--- duh bad luck! ---")
        exit()
def atm_menu():
    print("// ---- ATM ----- //")
    a = ("1 - Check Balance")
    b = ("2 - Deposit")
    c = ("3 - Withdraw")
    d = ("4 - Exit")
    choose_options = input(f"{a}\n{b}\n{c}\n{d}\n\nChoose option: ")
    if choose_options == "1":
        check_balance()
    elif choose_options == "2":
        deposit(atm_cash)
    elif choose_options == "3": 
        withdraw(atm_cash)
    elif choose_options == "4": 
        exit()
    else:
        print("Invalid option. Please try again.")
        atm_ui()
def check_balance():
    print(f"Current Balance: Rs. {atm_cash}")
    atm_menu()
def deposit(atm_cash):
    amount = float(input("Enter Amount To Depo - "))
    atm_cash += amount
    print("------// Adding Money Duhh //---")
    time.sleep(2)
    print(f"Successfully deposited! Current Balance: Rs. {atm_cash}")
    atm_menu()
def withdraw(atm_cash):
    amount = float(input("Enter Amount To Withdraw - "))
    print(f"Your Current Balance {atm_cash}")
    if amount > atm_cash:
        amount -= atm_cash
        return print(f"Insufficient funds ->> {amount}")
    atm_cash -= amount
    print("Withdrawing Money Duhh ---")
    time.sleep(2)
    print(f"Successfully withdrawn! Current Balance: Rs. {atm_cash}")
def exit():
    print("Exiting the ATM. Thank you for using our services!")
    time.sleep(2)
    quit()
atm_ui(incorrect_attempts=0)