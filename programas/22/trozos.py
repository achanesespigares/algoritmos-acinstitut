def fondo(mapa, aqui, vistos):
    vistos.add(aqui)
    for otro in mapa[aqui]:
        if otro not in vistos:
            fondo(mapa, otro, vistos)

def trozos(mapa):
    vistos = set()
    cuantos = 0
    for punto in mapa:
        if punto not in vistos:
            cuantos = cuantos + 1
            fondo(mapa, punto, vistos)
    return cuantos

triangulos = {"A": "BC", "B": "AC", "C": "AB", "D": "EF", "E": "DF", "F": "DE"}
print(trozos(triangulos))
