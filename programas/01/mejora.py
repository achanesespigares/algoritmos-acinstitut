notas = {"Ana": [5, 6, 7, 8.5],
         "Biel": [7, 3, 8, 7.5],
         "Carla": [2, 3, 4, 4.5],
         "David": [4, 4, 7.5, 7]}

def mejora(n):
    return n[-1] - n[0]

for nombre in notas:
    print(nombre, mejora(notas[nombre]))

print("Gana", max(notas, key=lambda nombre: mejora(notas[nombre])))
