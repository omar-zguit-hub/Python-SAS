def est_premier(n):
    if n < 2 :
        return False
    for i in range(2,n):
        if n % i == 0:  
            return False   
    return True  


def compter_premier(limit): 
    count = 0
    for i in range(2,limit+1):
        if est_premier(i) == True : 
            count += 1
    return count

print(est_premier(10)) 
print(compter_premier(100)) 
