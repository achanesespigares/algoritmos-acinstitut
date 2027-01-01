monedas = [10, 5, 2, 1]
sabe = {}

def mejor(falta):
    if falta == 0:
        return 0
    if falta not in sabe:
        prueba = []
        for moneda in monedas:
            if moneda <= falta:
                prueba.append(1 + mejor(falta - moneda))
        sabe[falta] = min(prueba)
    return sabe[falta]

print(mejor(40))
