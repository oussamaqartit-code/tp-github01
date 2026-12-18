ID = ["EQ001", "EQ002", "EQ003", "EQ002",
      "EQ004", "EQ001", "EQ005", "EQ003"]

# 1. Convertir la liste en ensemble
identifiants = set(ID)

# 2. Afficher les identifiants uniques
print("Identifiants uniques :", identifiants)

# 3. Nombre d'identifiants uniques
print("Nombre unique :", len(identifiants))

# 4. Comparer les nombres d'éléments
print("Taille de la liste :", len(ID))
print("Taille du set :", len(identifiants))

# 5. Identifier les identifiants apparaissant plusieurs fois
for element in identifiants:
    if ID.count(element) > 1:
        print(element, "apparaît plusieurs fois")
        