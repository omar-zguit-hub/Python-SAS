i = 1
while True: 
    nombre = int(input("Ton nombre : "))
    if nombre > 37 :
        print("Trop grand")  
    elif nombre == 37: 
        print(f"Bravo, trouvé en {i} essais") 
        break
    else:
        print("Trop petit")  
    i += 1   