constantes = {
    "temperature": 37.2,
    "frequence_cardiaque": 78,
    "frequence_respiratoire": 16,
    "saturation_oxygene": 98
}

# 1. Afficher toutes les constantes
print(constantes)

# 2. Afficher la température
print(constantes["temperature"])

# 3. Modifier la fréquence cardiaque
constantes["frequence_cardiaque"] = 82

# 4. Ajouter la pression artérielle
constantes["pression_arterielle"] = "120/80"

# 5. Afficher toutes les clés et valeurs
for cle, valeur in constantes.items():
    print(cle, ":", valeur)

# 6. Calculer la moyenne des valeurs numériques
somme = 0
compteur = 0

for valeur in constantes.values():
    if isinstance(valeur, (int, float)):
        somme += valeur
        compteur += 1

moyenne = somme / compteur
print("Moyenne :", moyenne)

# 7. Créer une liste contenant les noms des constantes
noms = list(constantes.keys())
print(noms)