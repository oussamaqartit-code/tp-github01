service_A = {"P001", "P002", "P003", "P004", "P005"}
service_B = {"P003", "P004", "P006", "P007"}

# 1. Afficher les patients du service A
print("Service A :", service_A)

# 2. Afficher les patients du service B
print("Service B :", service_B)

# 3. Patients suivis par les deux services
print("Patients communs :", service_A.intersection(service_B))

# 4. Patients uniquement dans le service A
print("Uniquement A :", service_A.difference(service_B))

# 5. Patients uniquement dans le service B
print("Uniquement B :", service_B.difference(service_A))

# 6. Tous les patients des deux services
tous = service_A.union(service_B)
print("Tous les patients :", tous)

# 7. Nombre total de patients distincts
print("Nombre total :", len(tous))