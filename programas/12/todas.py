N = 6

def cabe(puestas, columna):
    fila = len(puestas)
    for f, c in enumerate(puestas):
        if c == columna or abs(c - columna) == fila - f:
            return False
    return True

def busca(puestas):
    if len(puestas) == N:
        soluciones.append(puestas)
        return
    for columna in range(N):
        if cabe(puestas, columna):
            puestas.append(columna)
            busca(puestas)
            puestas.pop()

soluciones = []
busca([])
print(len(soluciones))
print(soluciones)
