H = int(input("Donner la hauteur H : "))

while H <= 0:
    H = int(input("Erreur ! Donner H > 0 : "))

for i in range(1, H + 1):
    for j in range(i):
        print("*", end="")
    print()