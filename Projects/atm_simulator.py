
balance = 5000

def show_menu():
    print("\n===== ATM =====")
    print("1. Check Balance")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Exit")

def check_balance():
    print("Current Balance: ₹", balance)

def deposit():
    global balance
    amount = int(input("enter your deposit amount: "))
    balance += amount
    print("Amount deposited successfully")
    print("Current balance= ",balance)

def withdraw():
    global balance
    withdrawed_amount= int(input("enter the amount to be withdrawed; "))
    if withdrawed_amount > balance:
        print("insufficient balance")
        print("current balance= ",balance)
    else:

        balance -= withdrawed_amount
        


