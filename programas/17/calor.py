def espera(grados):
    faltan = [0] * len(grados)
    pila = []
    for hoy in range(len(grados)):
        while pila and grados[pila[-1]] < grados[hoy]:
            dia = pila.pop()
            faltan[dia] = hoy - dia
        pila.append(hoy)
    return faltan

print(espera([22, 19, 17, 18, 21, 16, 24, 20]))
