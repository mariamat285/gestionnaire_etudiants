#--------------------AJOUTER ETUDIANT---------------------------------#
def ajouter_etudiant(liste_etudiants):
    nom = input("Nom de l'étudiant : ")
    prenom = input("Prénom de l'étudiant : ")

    if len(liste_etudiants) == 0:
        id_nouveau = "E0001"
    else:
        id_extrait = []
        for etudiant in liste_etudiants:
            id_numerique = int(etudiant['id'][1:])
            id_extrait.append(id_numerique)
        numero = max(id_extrait) + 1
        id_nouveau = f"E{numero:04}"

    nouvel_etudiant = {
    "id": id_nouveau,
    "nom": nom,
    "prenom": prenom,
    "notes": {}
    }
    liste_etudiants.append(nouvel_etudiant)
    return liste_etudiants
#----------------AJOUTER NOTE--------------------#
def ajouter_note(liste_etudiants):
    id_etu = input("Saisir l'id de l'etudiant (Exxxx)")
    for etudiant in liste_etudiants:
        if id_etu == etudiant['id']:
            etu_recherche = etudiant
    