equip = ["ECG", "IRM", "Scanner", "Échographe",
         "Moniteur multiparamétrique"]
# 1
print(equip)
# 2
equip.append("Défibrillateur")
# 3
equip.remove("Scanner")
# 4
if "ECG" in equip:
    print("Existe")
else:
    print("N'existe pas")
# 5
for x in equip:
    if len(x) > 8:
        print(x)
# 6
print(len(equip))
# 7
equip2 = equip.copy()
# 8
print(equip)
print(equip2)
