def ordena(numeros, cifras):
    for c in range(cifras):
        cajones = [[], [], [], [], [], [], [], [], [], []]
        for n in numeros:
            cifra = n // 10 ** c % 10
            cajones[cifra].append(n)
        numeros = []
        for cajon in cajones:
            numeros.extend(cajon)
    return numeros

print(ordena([412, 325, 97, 318, 405, 721, 95], 3))
