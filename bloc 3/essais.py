# 1.
    # tour 1, 1 + 0 = 1
    # tour 2, 1 + 2 = 3
    # tour 3, 3 + 3 = 6

total = 0
for n in range(1, 4):
    total = total + n  
    print("tour", n, "total", total)


# 2.
n = 1
# while n <= 3:
    # n = n + 1  : lorsque en enlève cette ligne ( infinite loop )
    # print("n à la sortie :", n)


# 3. 
# saute 4 avec continue et arrête-toi à 8 avec break
# 1 a 10 : 1,2,3,5,6,7
for i in range(1,11):
    if i == 4 :
        continue 
    if i == 8 :
        break 
    print(i)

# 4. 
while True :
    mot = input("entrer le mot 'stop' to stop programme  : ")
    if mot == "stop" :
        break
print("leaved")