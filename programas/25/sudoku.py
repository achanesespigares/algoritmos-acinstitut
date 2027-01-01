def reparte(pisan, turnos, puesto):
    libres = [x for x in pisan if x not in puesto]
    if not libres:
        return puesto
    examen = libres[0]
    ocupados = [puesto[y] for y in pisan[examen] if y in puesto]
    for turno in turnos:
        if turno not in ocupados:
            sale = reparte(pisan, turnos, puesto | {examen: turno})
            if sale:
                return sale
    return None

casillas = [(f, c) for f in range(4) for c in range(4)]
pisan = {}
for f, c in casillas:
    pisan[f, c] = []
    for a, b in casillas:
        bloque = (a // 2, b // 2) == (f // 2, c // 2)
        if (a == f or b == c or bloque) and (a, b) != (f, c):
            pisan[f, c].append((a, b))

pistas = {(1, 3): 3, (2, 0): 1, (3, 1): 4, (3, 2): 2}
sale = reparte(pisan, [1, 2, 3, 4], pistas)
for f in range(4):
    print([sale[f, c] for c in range(4)])
