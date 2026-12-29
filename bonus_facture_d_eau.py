Volume = float(input("Volume en m³ : "))

payer = 0
if Volume < 0 : 
    print("erreur if faut ")
if Volume >= 20 :
    payer = 6 * 2 + 14 * 5
    Volume = Volume - 20
    payer += Volume * 8
else:
    payer = 6 * 2  
print(f"a payer : {payer} DH")