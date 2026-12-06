import random

a1 = "a1"
a2 = "a2"
a3 = "a3"

COLA_PRICE = 4.50
FANTA_PRICE = 3.0
SPRITE_PRICE = 5.20
MONEY = random.randint(1, 15)

print(f"\nI have {MONEY}PLN.")

wybor = input('\nChoose a drink (Cola A1, Fanta A2, Sprite A3): ').strip().lower()

if a1 in wybor:
    cena = COLA_PRICE
    print(f"Price for cola is {COLA_PRICE} PLN.")
elif a2 in wybor:
    cena = FANTA_PRICE
    print(f"Price for fanta is {FANTA_PRICE} PLN.")
elif a3 in wybor:
    cena = SPRITE_PRICE
    print(f"Price for sprite is {SPRITE_PRICE} PLN.")

if MONEY == cena:
    print(f"Amount equal to price - no change given. Please take your drink.")
elif MONEY > cena:
    change = MONEY - cena
    print(f"Amount higher than price - giving {change:.2f}PLN change. Please take your drink.")
elif MONEY < cena:
    print("You don't have enough money!")