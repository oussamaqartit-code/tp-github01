Ch = input("Donner une chaîne : ")

Ch2 = ""

for i in range(len(Ch)):
    if Ch[i] not in Ch2:
        Ch2 = Ch2 + Ch[i]

print("Les caractères uniques :", Ch2)