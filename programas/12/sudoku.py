tablero = [
    [3, 0, 5, 0, 8, 0, 0, 2, 9],
    [0, 0, 0, 3, 0, 6, 0, 0, 0],
    [0, 2, 0, 0, 0, 0, 6, 0, 3],
    [0, 7, 9, 6, 0, 0, 1, 0, 0],
    [0, 1, 0, 2, 0, 7, 0, 6, 0],
    [0, 0, 3, 0, 0, 4, 7, 5, 0],
    [8, 0, 6, 0, 0, 0, 0, 9, 0],
    [0, 0, 0, 9, 0, 5, 0, 0, 0],
    [1, 9, 0, 0, 7, 0, 5, 0, 6],
]

def cabe(f, c, n):
    for k in range(9):
        if tablero[f][k] == n or tablero[k][c] == n:
            return False
        if tablero[f // 3 * 3 + k // 3][c // 3 * 3 + k % 3] == n:
            return False
    return True

def resuelve():
    for f in range(9):
        for c in range(9):
            if tablero[f][c] == 0:
                for n in range(1, 10):
                    if cabe(f, c, n):
                        tablero[f][c] = n
                        if resuelve():
                            return True
                        tablero[f][c] = 0
                return False
    return True

print(resuelve())
for fila in tablero:
    print(*fila)
