Ch = input("Donner une chaîne : ")

Ch2 = ""

for i in range(len(Ch)):
    Ch2 = Ch2 + Ch[i].upper()

print("La chaîne en majuscules :", Ch2)