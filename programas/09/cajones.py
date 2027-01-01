def ordena(notas):
    cajones = [0] * 11
    for nota in notas:
        cajones[nota] = cajones[nota] + 1
    salida = []
    for nota in range(11):
        salida.extend([nota] * cajones[nota])
    return salida

print(ordena([7, 5, 9, 5, 10, 3, 7, 7, 4, 5]))
