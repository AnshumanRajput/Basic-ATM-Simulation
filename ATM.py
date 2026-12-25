def is_valid_amount(amount):
    return 100 <= amount <= 10000 and amount % 100 == 0

def deposite(balance, amount):
    balance += amount
    print(f"Your new balance is {balance}")
    return balance

def withdraw(balance, amount):
    balance -= amount + 10
    print(f"Your new balance is {balance}")
    print("Note: A transaction fee of 10 has been deducted from your account.")
    return balance

def check_pin(entered):
    correct_pin = 4821
    if entered == correct_pin:
        print("PIN accepted.")
        return True
    return False

def transaction_status(balance, amount, transaction_type):
    if not is_valid_amount(amount):
        print("Transaction failed. Invalid amount.")
        return False
    elif transaction_type == "withdraw" and amount + 10 > balance:
        print("Transaction failed. Insufficient balance.")
        return False
    else:
        print("Transaction successful.")
        return True

def compound_intrest():
    principal = 10000
    interest_rate = 0.06
    balance = principal

    print("Year\tClosing Balance")
    for year in range(1, 4):
        balance *= 1 + interest_rate
        print(f"{year}\t{balance:.2f}")

def note_breakdown(amount):
    note_500 = amount // 500
    note_100 = (amount % 500) // 100
    print(f"Number of 500 notes: {note_500}")
    print(f"Number of 100 notes: {note_100}")

balance = 20000
attempts = 0

while attempts < 3:
    pin_text = input("Enter your PIN: ")
    if pin_text.isdecimal():
        entered_pin = int(pin_text)
    else:
        print("PIN must be entered as a number.")
        entered_pin = None

    if check_pin(entered_pin):
        print("     Welcome to the ATM!     ")
        while True:
            print(f"Current balance: {balance}")
            print("   What do you want to do?   ")
            print("         1. Deposit          ")
            print("         2. Withdraw         ")
            input_choice = input("Enter your choice (1 or 2): ")
            if input_choice in ("1", "2"):
                if input_choice == "1":
                    transaction_type = "deposit"
                    amount_prompt = "Enter the amount to deposit: "
                else:
                    transaction_type = "withdraw"
                    amount_prompt = "Enter the amount to withdraw: "

                amount_text = input(amount_prompt)
                while not amount_text.isdecimal():
                    print("Please enter a whole-number amount.")
                    amount_text = input(amount_prompt)
                amount = int(amount_text)

                if transaction_status(balance, amount, transaction_type):
                    if transaction_type == "deposit":
                        balance = deposite(balance, amount)
                    else:
                        balance = withdraw(balance, amount)
            else:
                print("Invalid choice.")
                continue

            print("Do you want note breakdown of your transaction? (yes/no) ")
            note_choice = input().lower()
            if note_choice == "yes":
                note_breakdown(amount)

            interest_choice = input(
                "Would you like to see compound interest for 10,000 rupees over 3 years? (yes/no): "
            ).lower()
            if interest_choice == "yes":
                compound_intrest()
            else:
                print("Okay, no compound-interest table.")

            continue_choice = input("Would you like to do another transaction? (yes/no): ").lower()
            if continue_choice != "yes":
                print(f"Thank you. Your final balance is {balance}.")
                print("Thank you for using the ATM.")
                break

        break

    else:
        attempts += 1
        if attempts < 3:
            print(f"Incorrect PIN. You have {3 - attempts} attempts left.")
        else:
            print("Too many incorrect attempts. Your card has been blocked.")

    

