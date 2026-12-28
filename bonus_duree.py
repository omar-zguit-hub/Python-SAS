# Durée en secondes 
duree_en_secondes = int(input("Durée en secondes : "))
en_heure = duree_en_secondes // 3600 # heures
reste_en_secondes = duree_en_secondes % 3600
en_minutes = reste_en_secondes // 60 # minutes
resete_en_minutes = reste_en_secondes % 60 #secondes
print(f"{en_heure}h {en_minutes}min {resete_en_minutes}s")
 