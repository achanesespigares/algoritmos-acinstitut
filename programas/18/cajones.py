cajones = [[] for _ in range(8)]

def cajon(clave):
    numero = 0
    for letra in clave:
        numero = numero * 37 + ord(letra)
    return numero % len(cajones)

def guarda(clave, valor):
    for pareja in cajones[cajon(clave)]:
        if pareja[0] == clave:
            pareja[1] = valor
            return
    cajones[cajon(clave)].append([clave, valor])

def busca(clave):
    for suya, valor in cajones[cajon(clave)]:
        if suya == clave:
            return valor
    return None

for nombre, nota in [("Ana", 7), ("Luis", 5), ("Marta", 9), ("Pau", 6), ("Zoe", 8)]:
    guarda(nombre, nota)
print(busca("Marta"), busca("Nora"))
print(cajones)
