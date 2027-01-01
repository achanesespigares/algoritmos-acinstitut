calles = [("Casa", "Parque"), ("Casa", "Mercado"), ("Casa", "Plaza"),
          ("Parque", "Plaza"), ("Parque", "Escuela"), ("Mercado", "Plaza"),
          ("Mercado", "Museo"), ("Plaza", "Escuela"), ("Plaza", "Puerto"),
          ("Museo", "Puerto"), ("Escuela", "Estación"), ("Puerto", "Estación")]

mapa = {}
for a, b in calles:
    mapa.setdefault(a, []).append(b)
    mapa.setdefault(b, []).append(a)

print(mapa["Plaza"])
print(len(mapa), "sitios")
