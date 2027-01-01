def maximo(lista):
    mayor = lista[0]
    mirados = []
    for x in lista:
        if x > mayor:
            mayor = x
        mirados.append(x)
        assert mayor == max(mirados)
    return mayor

print(maximo([3, 7, 2, 9, 4]))
print(maximo([-3, -1, -7]))
