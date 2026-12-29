Volume = float(input("Volume en m³ : "))
payer = 0
if Volume >= 0:
    if Volume <= 6:
        payer = Volume * 2
    elif Volume <= 20:
        payer = 6 * 2 + (Volume - 6) * 5
    else:
        payer = 6 * 2 + 14 * 5
        payer += (Volume - 20) * 8
    print(f"À payer : {payer:.2f} DH")
else:
    print("erreur : volume negatif")
