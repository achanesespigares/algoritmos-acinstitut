from math import ceil

grupos = [32, 27, 18, 25]
dias = 10

def llega(k):
    usados = 0
    for g in grupos:
        usados = usados + ceil(g / k)
    return usados <= dias

def menor():
    a = 1
    b = max(grupos)
    while a < b:
        m = (a + b) // 2
        if llega(m):
            b = m
        else:
            a = m + 1
    return a

print(menor())
