N = 6

def cabe(puestas, columna):
    fila = len(puestas)
    for f, c in enumerate(puestas):
        if c == columna or abs(c - columna) == fila - f:
            return False
    return True

def coloca(puestas):
    if len(puestas) == N:
        return True
    for columna in range(N):
        if cabe(puestas, columna):
            puestas.append(columna)
            if coloca(puestas):
                return True
            puestas.pop()
    return False

puestas = []
print(coloca(puestas), puestas)
