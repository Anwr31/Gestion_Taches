
taches = []

while True:
    print("\n=== GESTION DES TÂCHES ===")
    print("1. Ajouter une tâche")
    print("2. Afficher les tâches")
    print("3. Rechercher une tâche")
    print("4. Modifier une tâche")
    print("5. Supprimer une tâche")
    print("6. Marquer comme terminée")
    print("0. Quitter")

    choix = input("Votre choix : ")

    # 1 - Ajouter une tâche
    if choix == "1":
        titre = input("Titre de la tâche : ").strip()

        if titre == "":
            print("Erreur : le titre ne peut pas être vide.")
        else:
            taches.append({
                "titre": titre,
                "terminee": False
            })
            print("Tâche ajoutée avec succès.")

    # 2 - Afficher les tâches
    elif choix == "2":
        if len(taches) == 0:
            print("Aucune tâche enregistrée.")
        else:
            for i, tache in enumerate(taches, start=1):
                if tache["terminee"]:
                    statut = "Terminée"
                else:
                    statut = "À faire"

                print(f"{i}. {tache['titre']} [{statut}]")

    # 3 - Rechercher une tâche
    elif choix == "3":
        mot_cle = input("Mot-clé à rechercher : ").strip().lower()
        trouve = False

        for i, tache in enumerate(taches, start=1):
            if mot_cle in tache["titre"].lower():
                print(f"{i}. {tache['titre']}")
                trouve = True

        if not trouve:
            print("Aucune tâche correspondante trouvée.")

    # 4 - Modifier une tâche
    elif choix == "4":
        if len(taches) == 0:
            print("Aucune tâche à modifier.")
        else:
            for i, tache in enumerate(taches, start=1):
                print(f"{i}. {tache['titre']}")

            saisie = input("Numéro de la tâche à modifier : ").strip()

            if not saisie.isdigit() or int(saisie) < 1 or int(saisie) > len(taches):
                print("Erreur : numéro de tâche inexistant.")
            else:
                numero = int(saisie)
                nouveau_titre = input("Nouveau titre : ").strip()

                if nouveau_titre == "":
                    print("Erreur : le titre ne peut pas être vide.")
                else:
                    taches[numero - 1]["titre"] = nouveau_titre
                    print("Tâche modifiée avec succès.")

    # 5 - Supprimer une tâche
    elif choix == "5":
        if len(taches) == 0:
            print("Aucune tâche à supprimer.")
        else:
            for i, tache in enumerate(taches, start=1):
                print(f"{i}. {tache['titre']}")

            saisie = input("Numéro de la tâche à supprimer : ").strip()

            if not saisie.isdigit() or int(saisie) < 1 or int(saisie) > len(taches):
                print("Erreur : numéro de tâche inexistant.")
            else:
                numero = int(saisie)

                confirmation = input(
                    f"Supprimer « {taches[numero - 1]['titre']} » ? (o/n) : "
                ).strip().lower()

                if confirmation == "o":
                    taches.pop(numero - 1)
                    print("Tâche supprimée.")
                else:
                    print("Suppression annulée.")

    # 6 - Marquer une tâche comme terminée
    elif choix == "6":
        if len(taches) == 0:
            print("Aucune tâche à terminer.")
        else:
            for i, tache in enumerate(taches, start=1):
                if tache["terminee"]:
                    statut = "Terminée"
                else:
                    statut = "À faire"

                print(f"{i}. {tache['titre']} [{statut}]")

            saisie = input("Numéro de la tâche à terminer : ").strip()

            if not saisie.isdigit() or int(saisie) < 1 or int(saisie) > len(taches):
                print("Erreur : numéro de tâche inexistant.")
            else:
                numero = int(saisie)

                if taches[numero - 1]["terminee"]:
                    print("Cette tâche est déjà terminée.")
                else:
                    taches[numero - 1]["terminee"] = True
                    print("Tâche marquée comme terminée avec succès.")

    # 0 - Quitter
    elif choix == "0":
        print("Au revoir !")
        break

    else:
        print("Erreur : choix invalide. Veuillez réessayer.")
