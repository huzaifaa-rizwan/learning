balance = 1000
print(f"Current account balance is {balance}")

while True:
    amount=int(input("Enter amount to withdraw : "))

    if amount <= 0:
        print("Not a valid amount")

    elif amount > balance:
        print("Not enough balance")

    else:
        balance = balance - amount
        print("Remaining balance is : ", balance)
