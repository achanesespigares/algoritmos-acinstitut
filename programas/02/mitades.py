def esta(x, lista):
    a = 0
    b = len(lista) - 1
    while a <= b:
        m = (a + b) // 2
        if lista[m] == x:
            return True
        if lista[m] < x:
            a = m + 1
        else:
            b = m - 1
    return False

print(esta(100, range(100)))
