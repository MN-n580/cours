import csv
import sys
from pathlib import Path

#print("0", sys.argv[0])
#print("1", sys.argv[1])
#print("2", sys.argv[2])
#print("3", sys.argv[3])

fichier_csv = sys.argv[1]
ip = sys.argv[3]

compteur = 0

with open(fichier_csv, 'r', encoding='utf-8') as f:
    lignes_csv = csv.reader(f)

    for ligne in lignes_csv:
        if ip in ligne:
            compteur += 1

print(f"Nombre d'occurence de l'@IP : {ip} : {compteur} ")
# "Usage : python ip_log.py nom_fichier.csv -ip val_@ip"

