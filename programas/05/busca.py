def busca(x, lista):
    a = 0
    b = len(lista) - 1
    while a <= b:
        m = (a + b) // 2
        if lista[m] == x:
            return m
        if lista[m] < x:
            a = m + 1
        else:
            b = m - 1
    return None

socios = [3, 8, 11, 17, 24, 29, 35, 41, 46, 52, 60, 64, 73, 85, 92]
print(busca(73, socios))
print(busca(30, socios))
