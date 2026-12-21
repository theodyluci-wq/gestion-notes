def menu():
    print("\n1. Ajouter une note")
    print("2. Afficher les notes")
    print("3. Calculer la moyenne")
    print("0. Quitter")
    return input("Choix : ")

def main():
    while True:
        choix = menu()
        if choix == "0":
            break
        print("Fonction pas encore disponible.")

main()