from math import dist, exp
from random import random, randrange, seed

seed(27)    # quita esta línea, y cada vez saldrá una cosa
sitios = [(75, 95), (85, 10), (40, 50), (35, 25), (60, 45), (85, 25),
          (10, 35), (20, 45), (55, 25), (85, 85), (20, 70), (10, 55),
          (30, 85), (95, 35), (80, 70), (5, 15)]

def largo(ruta):
    total = 0
    for i in range(len(ruta)):
        total = total + dist(ruta[i - 1], ruta[i])
    return total

ruta = sitios
calor = 20
while calor > 0.5:
    i, j = randrange(len(ruta)), randrange(len(ruta))
    if i < j:
        otra = ruta[:i] + ruta[i:j + 1][::-1] + ruta[j + 1:]
        peor = largo(otra) - largo(ruta)
        if peor < 0 or random() < exp(-peor / calor):
            ruta = otra
    calor = calor * 0.999

print(round(largo(ruta)), "km")
