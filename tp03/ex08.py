Ch = input("Donner une chaîne : ")
Car = input("Donner un caractère : ")

C = 0

if len(Car) == 1:
    for i in range(len(Ch)):
        if Ch[i] == Car:
            C = C + 1

    print("Le nombre d'occurrences est :", C)
else:
    print("Veuillez donner un seul caractère")