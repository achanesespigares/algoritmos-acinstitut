def repetido(numeros):
    vistos = set()
    for x in numeros:
        if x in vistos:
            return True
        vistos.add(x)
    return False

print(repetido(range(100)))
