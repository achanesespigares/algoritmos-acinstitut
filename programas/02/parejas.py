def repetido(numeros):
    for i in range(len(numeros)):
        for j in range(i):
            if numeros[i] == numeros[j]:
                return True
    return False

print(repetido(range(100)))
