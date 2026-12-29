Note = float(input("Note sur 20 : "))

if Note > 0 and Note <= 20:
    if Note >= 16 :
        print(f"Mention : Très bien")
    elif Note >= 14 : 
        print(f"Mention : Bien")
    elif Note >= 12 : 
        print(f"Mention : Assez bien")
    elif Note >= 10 : 
        print(f"Mention : Passable")
    else: 
        print(f"Mention : Non admis")
else :
    print(f"Mention : Note invalide")
