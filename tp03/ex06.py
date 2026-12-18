Ch = input("Donner une chaîne : ")

Inv = ""

for i in range(len(Ch) - 1, -1, -1):
    Inv = Inv + Ch[i]

print("La chaîne inversée est :", Inv)