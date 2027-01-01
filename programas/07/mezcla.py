def mezcla(a, b):
    junta = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            junta.append(a[i])
            i = i + 1
        else:
            junta.append(b[j])
            j = j + 1
    return junta + a[i:] + b[j:]

def ordena(lista):
    if len(lista) <= 1:
        return lista
    m = len(lista) // 2
    return mezcla(ordena(lista[:m]), ordena(lista[m:]))

print(mezcla([2, 5, 8, 9], [1, 3, 4, 7]))
print(ordena([5, 2, 9, 8, 3, 7, 1, 4]))
