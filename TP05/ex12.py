equipements = {
    "ECG001": "Fonctionnel",
    "IRM001": "En maintenance",
    "SCN001": "Fonctionnel",
    "ECH001": "Hors service"
}

# 1. Afficher tous les équipements
print(equipements)

# 2. Afficher l'état de IRM001
print(equipements["IRM001"])

# 3. Ajouter un nouvel équipement
equipements["DEF001"] = "Fonctionnel"

# 4. Modifier l'état de ECH001
equipements["ECH001"] = "En maintenance"

# 5. Supprimer SCN001
del equipements["SCN001"]

# 6. Afficher uniquement les équipements fonctionnels
for code, etat in equipements.items():
    if etat == "Fonctionnel":
        print(code, ":", etat)

# 7. Compter le nombre total d'équipements
print("Total :", len(equipements))

# 8. Compter les équipements fonctionnels
compteur = 0

for etat in equipements.values():
    if etat == "Fonctionnel":
        compteur += 1

print("Équipements fonctionnels :", compteur)