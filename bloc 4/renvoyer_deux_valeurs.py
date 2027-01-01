def calculation(a, b):
    return a + b, a - b


a = int(input("a : "))
b = int(input("b : "))

somme , difference = calculation(a,b)

assert calculation(12, 5) == (17, 7)
assert calculation(5, 12) == (17, -7)

print(f"somme : {somme} , difference : {difference}")
