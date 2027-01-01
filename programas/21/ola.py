from collections import deque

def ola(mapa, inicio):
    pasos = {inicio: 0}
    cola = deque([inicio])
    while cola:
        aqui = cola.popleft()
        for otro in mapa[aqui]:
            if otro not in pasos:
                pasos[otro] = pasos[aqui] + 1
                cola.append(otro)
    return pasos

mapa = {"Casa": ["Parque", "Mercado", "Plaza"],
        "Parque": ["Casa", "Plaza", "Escuela"],
        "Mercado": ["Casa", "Plaza", "Museo"],
        "Plaza": ["Casa", "Parque", "Mercado", "Escuela", "Puerto"],
        "Escuela": ["Parque", "Plaza", "Estación"],
        "Museo": ["Mercado", "Puerto"],
        "Puerto": ["Plaza", "Museo", "Estación"],
        "Estación": ["Escuela", "Puerto"]}
print(ola(mapa, "Casa"))
