def calculatrice():
    print("Ma Prémiere realisation by ::) DOCTEUR STYVO ")
    while True:
        print("\nChoisis une opération :")
        print("1. Somme")
        print("2. Différence")
        print("3. Multiplication")
        print("4. Quitter")

        choix = input("Entrer ton choix (1-4) : ")

        if choix == "4":
            print("Programme terminé.")
            break

        a = float(input("Entrer le premier nombre : "))
        b = float(input("Entrer le deuxième nombre : "))

        if choix == "1":
            print("Résultat :", a + b)
        elif choix == "2":
            print("Résultat :", a - b)
        elif choix == "3":
            print("Résultat :", a * b)
        else:
            print("Choix invalide.")

calculatrice()
