import random

money = random.randint(100, 250)
OPEN_COST = 12.50
opened = 0
inv_value = 0.00
start_budget = money

while True:

    print(f"\nI have {money:.2f}zł budget and the value of my inventory is {inv_value:.2f}zł.")
    print(f"\nI have opened {opened} cases.")

    if money < OPEN_COST:
        print("You don't have enough money to open a case.")
        break

    wybor = input("\nDo you want to open a case? yes/no ").strip().lower()

    
    if wybor == "no":
        print("No then... coward.")
        break
    elif wybor == "yes":
        money -= OPEN_COST
        opened += 1

        drop = random.randint(1, 100)
        if drop <= 70:
            print(f"Congratulations! You won a blue rarity skin with a value of 2.00PLN!")
            inv_value += 2.00
        elif drop <= 90:
            print('Congratulations! You won a purple rarity skin with a value of 15.00PLN!')
            inv_value += 15.00
        elif drop <=98:
            print(f"Congratulations! You won a red rarity skin with a value of 75.00PLN!")
            inv_value += 75.00
        else:
            knife_value = random.randint(250, 1500)
            print(f"Congratulations! You won a golden rarity knife with a value of {knife_value:.2f}PLN!!!!!")
            inv_value += knife_value