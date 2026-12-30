n = int(input("N : "))
i = 0
max = n

while n != 1:

    if n % 2 == 0:
        n //= 2
    else:
        n = (n * 3) + 1
    i += 1
    if n > max:
        max = n

print(f"{i} etapes, max : {max}")
