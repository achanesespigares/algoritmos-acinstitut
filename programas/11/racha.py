def racha(duran, cabe):
    a = 0
    suma = 0
    mejor = 0
    for b in range(len(duran)):
        suma = suma + duran[b]
        while suma > cabe:
            suma = suma - duran[a]
            a = a + 1
        mejor = max(mejor, b - a + 1)
    return mejor

print(racha([4, 3, 5, 2, 6, 3, 2, 4, 2, 5], 15))
