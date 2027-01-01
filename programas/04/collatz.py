def pasos(n):
    cuantos = 0
    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        cuantos = cuantos + 1
    return cuantos

for n in [6, 7, 27]:
    print(n, pasos(n))
