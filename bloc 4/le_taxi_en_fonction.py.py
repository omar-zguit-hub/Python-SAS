def prix_course(compteur, heure):
    if compteur > 0 and (heure > 0 and heure <= 23):
        if (heure < 6 or heure >= 20 ) :
            compteur *= 1.5 
            return compteur
        else: 
            return compteur
    else :
        print("erreur, il doit entrer le prix positive et heure entre 0 et 23")


compteur = int(input("Prix au compteur : "))
heure = int(input("Heure (0 à 23) : "))

assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15.0
assert prix_course(10, 5) == 15.0
print(f"À payer : {compteur} DH") 
 











