clases = [("A", 9, 14), ("B", 9.5, 11), ("C", 11, 12.5),
          ("D", 12.5, 14), ("E", 14, 16)]

def acaba(clase):
    return clase[2]

libre = 0
elegidas = []
for clase in sorted(clases, key=acaba):
    nombre, empieza, termina = clase
    if empieza >= libre:
        elegidas.append(nombre)
        libre = termina

print(elegidas)
