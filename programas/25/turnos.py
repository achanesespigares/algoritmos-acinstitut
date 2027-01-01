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

pisan = {"A": "DG", "B": "CDF", "C": "BF", "D": "ABEGH", "E": "DFHI",
         "F": "BCEI", "G": "ADHI", "H": "DEGI", "I": "EFGH"}
print(reparte(pisan, [1, 2, 3], {}))
