import json
#------------------CHARGER CONFIG----------------------#
def  charger_config(nom_classe):
    
    try:
        with open(f"data/{nom_classe}/config.json", "r", encoding="UTF-8") as fichier:
            config = json.load(fichier)
        return config
    except Exception as e:
        print(f"Erreur {e}")
        return {}
#------------------CHARGER ETUDIANTS---------------------#
def  charger_etudiants(nom_classe):
    try:
        with open(f"data/{nom_classe}/etudiants.json", "r", encoding="UTF-8") as fichier:
            config_etudiants = json.load(fichier)
        return config_etudiants
    except Exception as e:
        print(f"Erreur {e}")
        return []



























