# ============================================
#  La notion · Variables, types et affichage =
# ============================================
# 1. 
#   12 : entier 
#   "12" : chaine de caractere 
#   12.5 : réel
en = 12
ch = "12"
r = 12.5
print(type(en)) # int
print(type(ch)) # str
print(type(r))  # float

# 2. 
num = input("saisir un nombre :")
print(num * 2) # sans int() prend un entré comme chaine de caratere

# 3. 
a = 1
b = 2

c = a
a = b
b = c 
print("a :",a, "b :",b)

