import random

PIN = 7747
attempts = 3
account_balance = random.randint(500, 3500)

while attempts > 0:
    entered_pin = input("Type PIN number: ")
    if entered_pin == str(PIN):
        print("PIN is correct!")
        break
    else:
        attempts -= 1
        print(f"PIN is incorrect! Tries left: {attempts}")
    
if attempts == 0:
    print("No more tries left. Your card is blocked!")
    exit()

while True:
    interaction = input(
                "What do you want to do? (check balance/withdraw/deposit/end):"
            ).strip().lower()
    if interaction == "deposit":
        dep = float(input("How much would you like to deposit? "))
        account_balance += dep
        print(f"Your new balance is {account_balance:.2f} PLN")
    
    elif interaction == "check balance":
        print(f"Your banalce is {account_balance:.2f} PLN.")

    elif interaction == "withdraw":
        wit = float(input("How much would you like to withdraw? "))
        account_balance -= wit
        print(f"Your new balance is {account_balance:.2f} PLN")
    elif interaction == "end":
        print("Have a great day! Please remove your card.")
        break
