Ch = input("Donner une chaîne : ")

Ch = Ch.replace(" ", "").lower()

Inv = ""

for i in range(len(Ch) - 1, -1, -1):
    Inv = Inv + Ch[i]

if Ch == Inv:
    print("C'est un palindrome")
else:
    print("Ce n'est pas un palindrome")