def potencia(x, n):
    if n == 0:
        return 1
    mitad = potencia(x, n // 2)
    if n % 2 == 0:
        return mitad * mitad
    return mitad * mitad * x

print(potencia(3, 13))
print(potencia(2, 100))
