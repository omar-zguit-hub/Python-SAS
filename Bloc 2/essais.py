# 1.
n = int(input("entrer un nombre :"))
if n % 2 == 0 :
    print(f"{n} est pair")
else :
    print(f"{n} est impair")

# 2.
# 17 : mineur
# 18,19 : majeur 

# 3.
note = 16
if note >= 10:
    print("passable") 
elif note >= 14:
    print("bien")
else:
    print("non admis")
# dans cette exemple il s'execute "passable" par ce que le premiere condition est vrai


# 4. 
if note > 0 and note < 20 :
    print(note > 0 and note < 20)  # true
if not(note > 0 and note < 20) :
    print(not(note > 0 and note < 20)) # false

 