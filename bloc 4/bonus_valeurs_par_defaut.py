def calul_total(prix,remise=0,frais=5):
    if prix > 0 and remise >= 0 and frais >= 0:
        return prix - (prix * remise/100) + frais

print(calul_total(200,frais=0))