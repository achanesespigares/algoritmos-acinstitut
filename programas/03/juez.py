from random import randint, seed

seed(14)    # quita esta línea y cada vez probará otras listas

def rapido(lista):
    orden = sorted(lista)
    return orden[-1] * orden[-2]

def lento(lista):
    mejor = lista[0] * lista[1]
    for i in range(len(lista)):
        for j in range(i):
            if lista[i] * lista[j] > mejor:
                mejor = lista[i] * lista[j]
    return mejor

for intento in range(1, 1001):
    lista = [randint(-9, 20) for k in range(4)]
    if rapido(lista) != lento(lista):
        print("Intento", intento, lista)
        print("El rápido dice", rapido(lista), "y el lento,", lento(lista))
        break
