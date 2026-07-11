from datetime import datetime
import os 
import json
#-------------------INITIALISER LOG ------------------------#
def initialiser_log(nom_classe):
    if not os.path.exists("data/logs"):
        os.makedirs("data/logs")
    chemin_log = f"data/logs/{nom_classe}.log"
    return chemin_log
#-------------------------ECRIRE LOG-----------------------#
def ecrire_log(chemin_log, niveau, message):
    horodatage = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ligne = f"[{horodatage}] [{niveau}] {message}\n"
    try:
        with open(chemin_log, "a", encoding="UTF-8") as fichier:
            fichier.write(ligne)
    except Exception as e:
        print(f"Erreur log : {e}")
#---------------------LOG INFO-----------------------------#
def log_info(chemin_log, message):
    ecrire_log(chemin_log, "INFO", message)
#-------------------LOG ERREUR-----------------------------#
def log_erreur(chemin_log, message):
    ecrire_log(chemin_log, "ERREUR", message)













