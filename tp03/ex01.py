N = int(input("Donner un entier positif N : "))

while N <= 0:
    N = int(input("Erreur ! Donner N > 0 : "))

S = 0

for i in range(1, N + 1):
    S = S + 1 / i

print("La somme est :", S)