import os
import json
#--------------LISTER LES CLASSE----------------#
def lister_classe():
    classe = []
    try:
        chemin = 'data/' 
        contenu = os.listdir(chemin)
        for element in contenu:
            if element != "logs":
                classe.append(element)
        return classe
    except Exception as e:
        print(f"Erreur {e}")
        return []
    
#-----------VALIDER LE CHOIX------------------------#
def demander_choix_valide(message, min_val, max_val):
    choix = input(message)
    while not choix.isdigit() or int(choix) < min_val or int(choix) > max_val:
        choix = input("Choix indisponible! Veuillez réessayer\n" + message)
    return int(choix)

#------------AFFICHER LE MENU DES CLASSES----------#
def afficher_menu_classes(liste_classes):
    if len(liste_classes) != 0:
        print("Classes existantes :")
        liste_classes.append("Créer une nouvelle classe")
        for i,element in enumerate(liste_classes):
            print(f"{i+1}. {element}")
        
        choix = demander_choix_valide("votre choix :", 1, len(liste_classes))
    else:
        print("Aucune classe existante")
        liste_classes.append("Créer une nouvelle classe")
        print("1. Créer une nouvelle classe")
        choix = demander_choix_valide("votre choix :", 1, len(liste_classes))
    return liste_classes[choix - 1]
#----------CONFIGURER MATIERES----------#
def configurer_matieres(nom_classe):
    config = {}
    matiere = {}
    nbr_matiere = demander_choix_valide("Il y'a combien de matiére dans votre classe(maximum 30) :", 0, 30)
    for i in range(nbr_matiere):
        nom_matiere = input(f"le nom de la matiére {i} :\n") 
        matiere[nom_matiere] = demander_choix_valide("Son coefficient :\n",1, 50)
    config['matieres'] = matiere
    config['Seuil_reussite'] = demander_choix_valide("Son seuil de reussite :\n",0,20)
    with open(f"data/{nom_classe}/config.json", "w") as fichier:
        json.dump(config, fichier, indent=4)
    return config
#-----------CREER LES CLASSE----------#
def creer_classe():
    classes_existantes = lister_classe()
    nom = input("Nom de la nouvelle classe : ")
    while nom in classes_existantes:
        nom = input("Ce nom existe déjà, choisissez-en un autre : ")
    os.makedirs(f'data/{nom}')
    config = configurer_matieres(nom)
    return nom
#---------------SELECTIONNER CLASSE-----------------#
def selectionner_classe():
    liste_classes = lister_classe()
    choix = afficher_menu_classes(liste_classes)
    if choix == "Créer une nouvelle classe":
        nom = creer_classe()
    else:
        nom = choix
    return nom
    













