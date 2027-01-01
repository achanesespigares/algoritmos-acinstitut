numeros = [23, 41, 58, 67, 79, 94, 102, 118, 125, 139]
meta = 336
probados = 0

def busca(desde, falta, elegidos):
    global probados
    probados = probados + 1
    if falta == 0:
        return elegidos
    for i in range(desde, len(numeros)):
        sale = busca(i + 1, falta - numeros[i], elegidos + [numeros[i]])
        if sale:
            return sale
    return None

print(busca(0, meta, []))
print(probados, "grupos probados")
