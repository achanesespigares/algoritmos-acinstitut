from itertools import product

def grupos(cosas):
    cuantos = 0
    for grupo in product([0, 1], repeat=cosas):
        cuantos = cuantos + 1
    return cuantos

print(grupos(10))
