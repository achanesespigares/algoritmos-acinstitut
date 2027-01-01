def mochila(cosas, cabe):
    fila = [0] * (cabe + 1)
    for nombre, pesa, vale in cosas:
        for k in reversed(range(pesa, cabe + 1)):
            fila[k] = max(fila[k], fila[k - pesa] + vale)
    return fila[cabe]

cosas = [('cámara', 6, 30), ('libro', 5, 24), ('otro libro', 5, 24), ('agua', 2, 7)]
print(mochila(cosas, 10))
