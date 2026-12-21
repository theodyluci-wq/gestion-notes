notes = []

def menu():
    print("\n1. Ajouter une note")
    print("2. Afficher les notes")
    print("3. Calculer la moyenne")
    print("0. Quitter")
    return input("Choix : ")

def ajouter_note():
    note = float(input("Note sur 20 : "))
    if 0 <= note <= 20:
        notes.append(note)
        print("Note ajoutée.")
    else:
        print("La note doit être entre 0 et 20.")

def afficher_notes():
    if notes:
        print("Notes :", notes)
    else:
        print("Aucune note.")

def calculer_moyenne():
    if notes:
        print("Moyenne :", round(sum(notes) / len(notes), 2))
    else:
        print("Aucune note.")

def main():
    while True:
        choix = menu()
        if choix == "0":
            break
        elif choix == "1":
            ajouter_note()
        elif choix == "2":
            afficher_notes()
        elif choix == "3":
            calculer_moyenne()
        else:
            print("Choix invalide.")

main()