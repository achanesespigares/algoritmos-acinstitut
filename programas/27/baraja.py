def sorteos(primero, segundo, tercero):
    veces = {}
    for i in primero:
        for j in segundo:
            for k in tercero:
                mazo = ["A", "B", "C"]
                mazo[0], mazo[i] = mazo[i], mazo[0]
                mazo[1], mazo[j] = mazo[j], mazo[1]
                mazo[2], mazo[k] = mazo[k], mazo[2]
                orden = "".join(mazo)
                veces[orden] = veces.get(orden, 0) + 1
    return dict(sorted(veces.items()))

print("Con cualquiera:", sorteos([0, 1, 2], [0, 1, 2], [0, 1, 2]))
print("Con las que quedan:", sorteos([0, 1, 2], [1, 2], [2]))
