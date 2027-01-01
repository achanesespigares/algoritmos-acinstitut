from collections import deque

def cruces(orillas):
    salen = []
    for quien in range(4):
        if orillas[quien] == orillas[0]:
            nueva = list(orillas)
            nueva[0] = 1 - orillas[0]
            nueva[quien] = nueva[0]
            barquero, lobo, cabra, col = nueva
            if cabra == barquero or (cabra != lobo and cabra != col):
                salen.append(tuple(nueva))
    return salen

inicio, final = (0, 0, 0, 0), (1, 1, 1, 1)
viene = {inicio: None}
cola = deque([inicio])
while cola:
    aqui = cola.popleft()
    for otra in cruces(aqui):
        if otra not in viene:
            viene[otra] = aqui
            cola.append(otra)

camino = [final]
while viene[camino[-1]]:
    camino.append(viene[camino[-1]])
print(len(camino) - 1, "viajes")
for orillas in reversed(camino):
    print(orillas)
