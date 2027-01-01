def factorielle(n):
    if n == 1 or n == 0:
        return 1
    else:
        return n * factorielle(n-1)

def est_carre_parfait(nombre):
    for i in range(nombre + 1):
        if i * i == nombre :
            return True 
        else:
            return False

print(factorielle(0))    
print(est_carre_parfait(0)) 