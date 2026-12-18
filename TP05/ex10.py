groupe_A = {"Python", "C", "SQL", "Git"}
groupe_B = {"Python", "Java", "SQL", "Linux"}

# 1. Compétences communes
print("Communes :", groupe_A.intersection(groupe_B))

# 2. Compétences propres au groupe A
print("Propres à A :", groupe_A.difference(groupe_B))

# 3. Compétences propres au groupe B
print("Propres à B :", groupe_B.difference(groupe_A))

# 4. Toutes les compétences
print("Toutes :", groupe_A.union(groupe_B))

# 5. Vérifier si A possède toutes les compétences de B
print("A contient B :", groupe_A.issuperset(groupe_B))