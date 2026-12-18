N = int(input("Donner un entier positif : "))

S = 0
Temp = N

if N > 0:
    while Temp > 0:
        Chiffre = Temp % 10

        F = 1

        for i in range(1, Chiffre + 1):
            F = F * i

        S = S + F
        Temp = Temp // 10

    if S == N:
        print(N, "est un nombre fort")
    else:
        print(N, "n'est pas un nombre fort")
else:
    print("Erreur : donner un entier positif")