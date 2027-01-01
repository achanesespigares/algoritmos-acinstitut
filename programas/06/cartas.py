def ordena(cartas):
    for i in range(1, len(cartas)):
        carta = cartas[i]
        j = i
        while j > 0 and cartas[j - 1] > carta:
            cartas[j] = cartas[j - 1]
            j = j - 1
        cartas[j] = carta

mano = [7, 3, 9, 4, 8, 2]
ordena(mano)
print(mano)
