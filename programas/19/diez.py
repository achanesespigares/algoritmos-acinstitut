import heapq, random

random.seed(19)
mejores = []
entran = 0
for _ in range(10_000):
    puntos = random.random()
    if len(mejores) < 10:
        heapq.heappush(mejores, puntos)
        entran = entran + 1
    elif puntos > mejores[0]:
        heapq.heapreplace(mejores, puntos)
        entran = entran + 1

print("han entrado", entran)
