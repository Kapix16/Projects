import random

money = random.randint(100, 250)
OPEN_COST = 12.50
opened = 0
inv_value = 0.00
start_budget = money

while True:

    print(f"\nMam obecnie {money:.2f}zł budżetu oraz wartość mojego ekwipunku to {inv_value:.2f}zł.")
    print(f"\nOtworzyłem {opened} skrzynek.")

    if money < OPEN_COST:
        print("Nie masz wystarczająco środków aby otworzyć skrzynię.")
        break

    wybor = input("\nCzy chcesz otworzyć skrzynię? tak/nie ").strip().lower()

    
    if wybor == "nie":
        print("Nie to nie... cienias.")
        break
    elif wybor == "tak":
        money -= OPEN_COST
        opened += 1

        drop = random.randint(1, 100)
        if drop <= 70:
            print(f"Gratulację! Wylosowałeś skórkę niebieskiej rzadkości o niewiarygodnej wartości 2.00zł!")
            inv_value += 2.00
        elif drop <= 90:
            print('Gratulacje! Wylosowałeś skórkę fioletowej rzadkości o wartości 15.00zł!')
            inv_value += 15.00
        elif drop <=98:
            print(f"Gratulacje! Wylosowałeś skórkę czerwonej rzadkości o wartości 75.00zł!")
            inv_value += 75.00
        else:
            knife_value = random.randint(250, 1500)
            print(f"Gratulacje! Wylosowałeś nóż złotej rzadkości o wartości {knife_value:.2f}zł!!!!!")
            inv_value += knife_value