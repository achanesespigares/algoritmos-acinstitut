from random import choice, seed

seed(8)    # quita esta línea y cada vez elegirá otros

def ordena(lista):
    if len(lista) <= 1:
        return lista
    elegido = choice(lista)
    menores = []
    iguales = []
    mayores = []
    for x in lista:
        if x < elegido:
            menores.append(x)
        elif x == elegido:
            iguales.append(x)
        else:
            mayores.append(x)
    return ordena(menores) + iguales + ordena(mayores)

print(ordena([5, 2, 9, 8, 3, 7, 1, 4]))
