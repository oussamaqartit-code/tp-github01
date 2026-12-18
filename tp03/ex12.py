N = int(input("Donner un entier N : "))

for i in range(2, N + 1):

    Premier = True

    for j in range(2, i):
        if i % j == 0:
            Premier = False
            break

    if Premier:
        print(i)