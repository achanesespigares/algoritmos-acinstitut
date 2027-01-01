def mochila(cosas, cabe):
    tabla = [[0] * (cabe + 1)]
    for nombre, pesa, vale in cosas:
        arriba = tabla[-1]
        fila = []
        for k in range(cabe + 1):
            mejor = arriba[k]
            if pesa <= k:
                mejor = max(mejor, arriba[k - pesa] + vale)
            fila.append(mejor)
        tabla.append(fila)
    return tabla

cosas = [('cámara', 6, 30), ('libro', 5, 24), ('otro libro', 5, 24), ('agua', 2, 7)]
tabla = mochila(cosas, 10)
for fila in tabla:
    print(fila)
