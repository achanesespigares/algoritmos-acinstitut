cajones = [[] for _ in range(8)]

def cajon(nombre):
    numero = 0
    for letra in nombre:
        numero = numero * 37 + ord(letra)
    return numero % len(cajones)

def esta(nombre):
    for guardada in cajones[cajon(nombre)]:
        if guardada["nombre"] == nombre:
            return True
    return False

ficha = {"nombre": "Ana"}
cajones[cajon("Ana")].append(ficha)
print("Ana:", esta("Ana"))

ficha["nombre"] = "Eva"
print("Ana:", esta("Ana"))
print("Eva:", esta("Eva"))
