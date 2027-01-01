def impares(lineas):
    cuenta = {}
    for a, b in lineas:
        cuenta[a] = cuenta.get(a, 0) + 1
        cuenta[b] = cuenta.get(b, 0) + 1
    return [punto for punto in cuenta if cuenta[punto] % 2 == 1]

casa = ["AB", "BC", "CD", "DA", "AC", "BD", "DE", "EC"]
puentes = ["AB", "AB", "AC", "AC", "AD", "BD", "CD"]
print(impares(casa))
print(impares(puentes))
