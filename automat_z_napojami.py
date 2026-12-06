import random

a1 = "a1"
a2 = "a2"
a3 = "a3"

COLA_PRICE = 4.50
FANTA_PRICE = 3.0
SPRITE_PRICE = 5.20
MONEY = random.randint(1, 15)

print(f"\nMam {MONEY}zł.")

wybor = input('\nWybierz napój (Cola A1, Fanta A2, Sprite A3): ').strip().lower()

if a1 in wybor:
    cena = COLA_PRICE
    print(f"Cena za colę to {COLA_PRICE} zł.")
elif a2 in wybor:
    cena = FANTA_PRICE
    print(f"Cena za fantę to {FANTA_PRICE} zł.")
elif a3 in wybor:
    cena = SPRITE_PRICE
    print(f"Cena za sprite to {SPRITE_PRICE} zł.")

if MONEY == cena:
    print(f("Kwota równa cenie - nie wydaję reszty. Proszę odebrać napój."))
elif MONEY > cena:
    change = MONEY - cena
    print(f'Kwota wyższa od ceny - wydaję {change:.2f}zł reszty. Proszę odebrać napój.')
elif MONEY < cena:
    print("Nie masz wystarczająco środków!")