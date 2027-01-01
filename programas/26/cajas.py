def primera(cosas, cabe):
    cajas = []
    for cosa in cosas:
        sirven = [caja for caja in cajas if sum(caja) + cosa <= cabe]
        if sirven:
            sirven[0].append(cosa)
        else:
            cajas.append([cosa])
    return cajas

cosas = [2, 5, 2, 3, 2, 1, 6, 2, 7, 5, 7, 6]
print(len(primera(cosas, 10)), "cajas, por orden")
print(len(primera(sorted(cosas, reverse=True), 10)), "cajas, las grandes primero")
