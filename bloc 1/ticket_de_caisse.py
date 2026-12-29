# Ticket de caisse
Article = input("L''article : ")
prix = float(input("Prix : "))
quantite = int(input("Quantité : "))
remise_en_pors = float(input("Remise en % : "))

total = prix * quantite
remise = (total * remise_en_pors)/100
print(f"À payer : {(total - remise):.2f}")

 