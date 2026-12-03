correct_pin = 1234
print("Demo PIN is 1234")

balance = float(input("Enter account balance: "))
pin = int(input("Enter your PIN: "))

if pin != correct_pin:
    print("Incorrect PIN. Transaction cancelled.")
else:
    amount = float(input("Enter amount to withdraw: "))

    if amount <= 0:
        print("Invalid amount.")
    elif amount % 100 != 0:
        print("Amount must be in multiples of 100.")
    elif amount > balance:
        print("Insufficient balance.")
    else:
        balance = balance - amount
        print("Transaction successful. Please collect your cash.")
        print("Remaining balance =", balance)
