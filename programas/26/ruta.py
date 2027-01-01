from math import dist

sitios = [(75, 95), (85, 10), (40, 50), (35, 25), (60, 45), (85, 25),
          (10, 35), (20, 45), (55, 25), (85, 85), (20, 70), (10, 55),
          (30, 85), (95, 35), (80, 70), (5, 15)]

def largo(ruta):
    total = 0
    for i in range(len(ruta)):
        total = total + dist(ruta[i - 1], ruta[i])
    return total

def vecino(sitios):
    ruta, faltan = [sitios[0]], sitios[1:]
    while faltan:
        cerca = min(faltan, key=lambda s: dist(ruta[-1], s))
        faltan.remove(cerca)
        ruta.append(cerca)
    return ruta

def descruza(ruta):
    mejora = True
    while mejora:
        mejora = False
        for i in range(1, len(ruta)):
            for j in range(i + 1, len(ruta)):
                otra = ruta[:i] + ruta[i:j + 1][::-1] + ruta[j + 1:]
                if largo(otra) < largo(ruta) - 0.001:
                    ruta, mejora = otra, True
    return ruta

ruta = vecino(sitios)
print(round(largo(ruta)), "km, siempre al más cercano")
print(round(largo(descruza(ruta))), "km, después de descruzar")
