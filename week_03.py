
def toon_menu(menu):
    print("\n========== MENU ==========")
    for gerecht, prijs in menu.items():
        print(f"{gerecht.capitalize():15} €{prijs:.2f}")
    print("==========================\n")


def doe_bestelling(menu):
    gerecht = input("Wat wilt u bestellen? ").lower()

    if gerecht in menu:
        print(f"{gerecht.capitalize()} is besteld! Prijs: €{menu[gerecht]:.2f}")
    else:
        print("Sorry, dit gerecht staat niet op het menu.")


def main():
    menu = {
        "pizza": 12.50,
        "soep": 6.00,
        "pasta": 11.00,
        "salade": 8.50,
        "ijs": 4.50
    }

    print("Welkom bij Jemander's Restaurant!")

    while True:
        print("\n========== HOOFDMENU ==========")
        print("1 - Toon het menu")
        print("2 - Doe een bestelling")
        print("3 - Rond de bestelling af")

        keuze = input("Maak uw keuze (1, 2 of 3): ")

        if keuze == "1":
            toon_menu(menu)

        elif keuze == "2":
            doe_bestelling(menu)

        elif keuze == "3":
            print("Bedankt voor uw bestelling! Tot ziens!")
            break

        else:
            print("Ongeldige invoer. Probeer opnieuw.")


main()
