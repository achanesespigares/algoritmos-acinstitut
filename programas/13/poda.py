km = [[0, 9, 11, 5, 4],
      [9, 0, 10, 9, 6],
      [11, 10, 0, 6, 12],
      [5, 9, 6, 0, 8],
      [4, 6, 12, 8, 0]]
mejor = 999
miradas = 0

def busca(ruta, llevo):
    global mejor, miradas
    miradas = miradas + 1
    if len(ruta) == len(km):
        mejor = min(mejor, llevo + km[ruta[-1]][0])
        return
    for sitio in range(1, len(km)):
        if sitio not in ruta:
            total = llevo + km[ruta[-1]][sitio]
            if total < mejor:
                busca(ruta + [sitio], total)

busca([0], 0)
print(mejor, 'km, mirando', miradas)
