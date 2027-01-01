monedas = [4, 3, 1]

def mejor(falta):
    if falta == 0:
        return 0
    prueba = []
    for moneda in monedas:
        if moneda <= falta:
            prueba.append(1 + mejor(falta - moneda))
    return min(prueba)

print(mejor(6))
