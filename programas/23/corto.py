import heapq

def corto(mapa, inicio):
    mejor = {}
    pendientes = [(0, inicio)]
    while pendientes:
        minutos, aqui = heapq.heappop(pendientes)
        if aqui not in mejor:
            mejor[aqui] = minutos
            for otro, cuesta in mapa[aqui]:
                heapq.heappush(pendientes, (minutos + cuesta, otro))
    return mejor

calles = [("Casa", "Parque", 4), ("Casa", "Mercado", 3), ("Casa", "Plaza", 9),
          ("Parque", "Plaza", 3), ("Parque", "Escuela", 7), ("Mercado", "Plaza", 5),
          ("Mercado", "Museo", 9), ("Plaza", "Escuela", 5), ("Plaza", "Puerto", 6),
          ("Museo", "Puerto", 3), ("Escuela", "Estación", 12), ("Puerto", "Estación", 4)]
mapa = {}
for a, b, minutos in calles:
    mapa.setdefault(a, []).append((b, minutos))
    mapa.setdefault(b, []).append((a, minutos))
print(corto(mapa, "Casa"))
