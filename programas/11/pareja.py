def pareja(precios, vale):
    i = 0
    j = len(precios) - 1
    while i < j:
        suma = precios[i] + precios[j]
        if suma == vale:
            return precios[i], precios[j]
        if suma < vale:
            i = i + 1
        else:
            j = j - 1
    return None

precios = [3, 5, 8, 11, 14, 17, 22, 26]
print(pareja(precios, 28))
print(pareja(precios, 32))
