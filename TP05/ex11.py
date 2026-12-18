# Création du dictionnaire
patient = {
    "id": "P001",
    "nom": "Ahmed",
    "age": 25,
    "taille": 1.75,
    "poids": 70.5,
    "groupe_sanguin": "O+"
}

# 1. Afficher le dictionnaire complet
print(patient)

# 2. Afficher le nom
print(patient["nom"])

# 3. Afficher l'âge
print(patient["age"])

# 4. Afficher le groupe sanguin
print(patient["groupe_sanguin"])

# 5. Modifier le poids
patient["poids"] = 72.0

# 6. Ajouter la clé sexe
patient["sexe"] = "M"

# 7. Supprimer la clé taille
del patient["taille"]

# 8. Afficher toutes les clés
print(patient.keys())

# 9. Afficher toutes les valeurs
print(patient.values())

# 10. Parcourir le dictionnaire
for cle, valeur in patient.items():
    print(cle, ":", valeur)