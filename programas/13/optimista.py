km = [[0, 9, 11, 5, 4],
      [9, 0, 10, 9, 6],
      [11, 10, 0, 6, 12],
      [5, 9, 6, 0, 8],
      [4, 6, 12, 8, 0]]
mejor = 999
miradas = 0
entrar = [min(x for x in fila if x > 0) for fila in km]

def falta(ruta):
    return entrar[0] + sum(entrar[s] for s in range(len(km)) if s not in ruta)

def busca(ruta, llevo):
    global mejor, miradas
    miradas = miradas + 1
    if len(ruta) == len(km):
        mejor = min(mejor, llevo + km[ruta[-1]][0])
        return
    for sitio in sorted(range(1, len(km)), key=lambda s: km[ruta[-1]][s]):
        if sitio not in ruta:
            total = llevo + km[ruta[-1]][sitio]
            if total + falta(ruta + [sitio]) < mejor:
                busca(ruta + [sitio], total)

busca([0], 0)
print(mejor, 'km, mirando', miradas)
