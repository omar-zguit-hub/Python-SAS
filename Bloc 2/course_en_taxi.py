Prix_au_compteur = int(input("Prix au compteur : "))
Heure = int(input("Heure (0 à 23) : "))

if Prix_au_compteur > 0 and (Heure > 0 and Heure <= 23):
    if (Heure < 6 or Heure >= 20 ) :
        Prix_au_compteur *= 1.5
        print(f"À payer : {Prix_au_compteur} DH")
    else:
        print(f"À payer : {Prix_au_compteur} DH")
else :
    print("erreur, il doit entrer le prix positive et heure entre 0 et 23")
