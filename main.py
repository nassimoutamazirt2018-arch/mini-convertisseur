import utils

def menu():
    print("\n=== MINI CONVERTISSEUR ===")
    print("1 - Mètres → Kilomètres")
    print("2 - Kilomètres → Mètres")
    print("3 - Celsius → Fahrenheit")
    print("4 - Fahrenheit → Celsius")
    print("5 - Euros → Dollars")
    print("6 - Dollars → Euros")
    print("7 - Secondes → Minutes")
    print("8 - Minutes → Secondes")
    print("9 - Kilogrammes → Grammes")
    print("10 - Grammes → Kilogrammes")
    print("0 - Quitter")

while True:
    menu()
    choix = input("Votre choix : ")

    if choix == "1":
        m = float(input("Entrez les mètres : "))
        print("Résultat :", utils.metres_vers_km(m), "km")

    elif choix == "2":
        km = float(input("Entrez les kilomètres : "))
        print("Résultat :", utils.km_vers_metres(km), "m")

    elif choix == "3":
        c = float(input("Entrez les °C : "))
        print("Résultat :", utils.celsius_vers_fahrenheit(c), "°F")

    elif choix == "4":
        f = float(input("Entrez les °F : "))
        print("Résultat :", utils.fahrenheit_vers_celsius(f), "°C")

    elif choix == "5":
        e = float(input("Entrez les euros : "))
        print("Résultat :", utils.euros_vers_dollars(e), "$")

    elif choix == "6":
        d = float(input("Entrez les dollars : "))
        print("Résultat :", utils.dollars_vers_euros(d), "€")

    elif choix == "7":
        s = float(input("Entrez les secondes : "))
        print("Résultat :", utils.secondes_vers_minutes(s), "min")

    elif choix == "8":
        m = float(input("Entrez les minutes : "))
        print("Résultat :", utils.minutes_vers_secondes(m), "s")

    elif choix == "9":
        kg = float(input("Entrez les kilogrammes : "))
        print("Résultat :", utils.kg_vers_g(kg), "g")

    elif choix == "10":
        g = float(input("Entrez les grammes : "))
        print("Résultat :", utils.g_vers_kg(g), "kg")

    elif choix == "0":
        print("Au revoir")
        break

    else:
        print("Choix invalide")
