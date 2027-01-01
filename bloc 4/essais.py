# 1. 
# a = None car la function affiche le resultat avec print

# 2
# assert double(4) == 0
#        ^^^^^^^^^^^^^^
# AssertionError

# 3. 

def mention(note): 
    if note > 0 and note <= 20:
        if note >= 16 :
            print(f"Mention : Très bien")
        elif note >= 14 : 
            print(f"Mention : Bien")
        elif note >= 12 : 
            print(f"Mention : Assez bien")
        elif note >= 10 : 
            print(f"Mention : Passable")
        else: 
            print(f"Mention : Non admis")
    else :
        print(f"Mention : note invalide")


mention(15) # bien 
