monedas = [4, 3, 1]

def cuantas_goloso(falta):
    cuantas = 0
    for moneda in monedas:
        while moneda <= falta:
            cuantas = cuantas + 1
            falta = falta - moneda
    return cuantas

def mejor(falta):
    if falta == 0:
        return 0
    return 1 + min(mejor(falta - m) for m in monedas if m <= falta)

limite = monedas[0] + monedas[1]
for cantidad in range(1, limite):
    if cuantas_goloso(cantidad) > mejor(cantidad):
        print("Falla con", cantidad)
