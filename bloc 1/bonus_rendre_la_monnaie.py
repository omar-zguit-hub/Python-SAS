Monnaie_a_rendre = int(input("Monnaie à rendre : "))
print(f"Billets de 50 : {Monnaie_a_rendre // 50}")
Monnaie_a_rendre %= 50
print(f"Billets de 20 : {Monnaie_a_rendre // 20}")
Monnaie_a_rendre %= 20
print(f"Billets de 10 : {Monnaie_a_rendre // 10}")
Monnaie_a_rendre %= 10 
print(f"Billets de 5 : {Monnaie_a_rendre // 5}")
Monnaie_a_rendre %= 5 
print(f"Billets de 2 : {Monnaie_a_rendre // 2}")
Monnaie_a_rendre %= 2 
print(f"Billets de 1 : {Monnaie_a_rendre // 1}")