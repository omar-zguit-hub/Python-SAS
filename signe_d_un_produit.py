Premier_nombre = int(input("Premier nombre : ")) 
Deuxième_nombre = int(input("Deuxième nombre : ")) 
 
if (Premier_nombre < 0 and  Deuxième_nombre < 0) or  (Premier_nombre > 0 and  Deuxième_nombre > 0):
    print("Produit positif") 
elif Premier_nombre == 0 or Deuxième_nombre == 0 :
    print("Produit nul ")
else:
    print("Produit négatif ")
