from itertools import product

cajas = [8, 7, 6, 5, 4]
total = sum(cajas)
mejor = total

for caso in product([0, 1], repeat=len(cajas)):
    peso = 0
    for caja, va in zip(cajas, caso):
        peso = peso + caja * va
    diferencia = abs(total - 2 * peso)
    if diferencia < mejor:
        mejor = diferencia
        print(caso, "se llevan", diferencia)
