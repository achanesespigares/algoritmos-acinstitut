import heapq

lineas = {
    1: ["Playa", 1, "Mercado", 3, "Plaza", 1, "Teatro", 5, "Hospital"],
    2: ["Norte", 3, "Museo", 3, "Plaza", 4, "Río", 1, "Puerto"],
    3: ["Faro", 2, "Mercado", 1, "Museo", 3, "Jardín", 2, "Campus"],
    4: ["Feria", 4, "Río", 5, "Teatro", 2, "Campus", 2, "Estadio"]}
cambio = 4

mapa = {}
def une(a, b, minutos):
    mapa.setdefault(a, []).append((b, minutos))
    mapa.setdefault(b, []).append((a, minutos))

for linea, l in lineas.items():
    for i in range(0, len(l) - 2, 2):
        une((l[i], linea), (l[i + 2], linea), l[i + 1])
for a in list(mapa):
    for b in list(mapa):
        if a[0] == b[0] and a[1] < b[1]:
            une(a, b, cambio)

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

mejor = corto(mapa, ("Faro", 3))
for estacion in ["Plaza", "Río", "Feria"]:
    print(estacion, {p[1]: mejor[p] for p in sorted(mejor) if p[0] == estacion})
