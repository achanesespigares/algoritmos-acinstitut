import heapq

def corto(mapa, inicio):
    mejor = {}
    pendientes = [(0, inicio)]
    while pendientes:
        gasto, aqui = heapq.heappop(pendientes)
        if aqui not in mejor:
            mejor[aqui] = gasto
            for otro, cuesta in mapa[aqui]:
                heapq.heappush(pendientes, (gasto + cuesta, otro))
    return mejor

mapa = {"Pueblo": [("Valle", 5), ("Cima", 8)],
        "Cima": [("Valle", -6)],
        "Valle": []}
print(corto(mapa, "Pueblo"))
