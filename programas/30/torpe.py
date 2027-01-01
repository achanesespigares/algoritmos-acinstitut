import heapq

lineas = {
    1: ["Playa", 1, "Mercado", 3, "Plaza", 1, "Teatro", 5, "Hospital"],
    2: ["Norte", 3, "Museo", 3, "Plaza", 4, "Río", 1, "Puerto"],
    3: ["Faro", 2, "Mercado", 1, "Museo", 3, "Jardín", 2, "Campus"],
    4: ["Feria", 4, "Río", 5, "Teatro", 2, "Campus", 2, "Estadio"]}
cambio = 4

mapa = {}
for linea, l in lineas.items():
    for i in range(0, len(l) - 2, 2):
        a, minutos, b = l[i:i + 3]
        mapa.setdefault(a, []).append((b, minutos, linea))
        mapa.setdefault(b, []).append((a, minutos, linea))

def corto(mapa, inicio):
    mejor = {}
    pendientes = [(0, inicio, 0)]
    while pendientes:
        minutos, aqui, vengo = heapq.heappop(pendientes)
        if aqui not in mejor:
            mejor[aqui] = minutos
            for otra, cuesta, linea in mapa[aqui]:
                if vengo and linea != vengo:
                    cuesta = cuesta + cambio
                heapq.heappush(pendientes, (minutos + cuesta, otra, linea))
    return mejor

mejor = corto(mapa, "Faro")
for estacion in ["Plaza", "Río", "Feria"]:
    print(estacion, mejor[estacion])
