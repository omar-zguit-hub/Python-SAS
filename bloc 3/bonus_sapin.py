Hauteur = int(input("Hauteur : "))

for i in range(1, Hauteur + 1):
    print(" " * (Hauteur - i) + "*" * (2 * i - 1))