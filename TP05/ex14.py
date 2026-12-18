patients = {
    "P001": {"nom": "Ahmed", "age": 25, "temperature": 37.1},
    "P002": {"nom": "Sara", "age": 30, "temperature": 36.8},
    "P003": {"nom": "Youssef", "age": 40, "temperature": 37.5}
}

# 1. Afficher les informations de tous les patients
for identifiant, informations in patients.items():
    print(identifiant, informations)

# 2. Afficher le nom du patient P002
print(patients["P002"]["nom"])

# 3. Afficher la température du patient P003
print(patients["P003"]["temperature"])

# 4. Ajouter un quatrième patient
patients["P004"] = {
    "nom": "Omar",
    "age": 22,
    "temperature": 37.0
}

# 5. Modifier l'âge du patient P001
patients["P001"]["age"] = 26

# 6. Calculer la température moyenne
somme = 0

for informations in patients.values():
    somme += informations["temperature"]

moyenne = somme / len(patients)

print("Température moyenne :", moyenne)

# 7. Afficher les patients dont la température > 37.0
for identifiant, informations in patients.items():
    if informations["temperature"] > 37.0:
        print(identifiant, informations["nom"])

# 8. Afficher le nombre total de patients
print("Nombre total :", len(patients))