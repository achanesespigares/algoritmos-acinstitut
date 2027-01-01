def cambio(falta, monedas):
    dado = []
    for moneda in monedas:
        while moneda <= falta:
            dado.append(moneda)
            falta = falta - moneda
    return dado

print(cambio(8, [10, 5, 2, 1]))
print(cambio(6, [4, 3, 1]))
