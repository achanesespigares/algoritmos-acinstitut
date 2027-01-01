def cambios(a, b):
    tabla = [list(range(len(b) + 1))]
    for i in range(1, len(a) + 1):
        fila = [i]
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                fila.append(tabla[i - 1][j - 1])
            else:
                fila.append(1 + min(tabla[i - 1][j], fila[j - 1], tabla[i - 1][j - 1]))
        tabla.append(fila)
    return tabla[-1][-1]

print(cambios('murciélago', 'mucielago'))
print(cambios('vaca', 'vara'), cambios('vaca', 'barca'))
