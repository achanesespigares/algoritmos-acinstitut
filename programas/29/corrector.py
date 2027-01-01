texto = """En un lugar de la Mancha, de cuyo nombre no quiero acordarme,
no ha mucho tiempo que vivía un hidalgo de los de lanza en astillero,
adarga antigua, rocín flaco y galgo corredor. Una olla de algo más vaca
que carnero, salpicón las más noches, duelos y quebrantos los sábados,
lantejas los viernes, algún palomino de añadidura los domingos,
consumían las tres partes de su hacienda."""
letras = "abcdefghijklmnñopqrstuvwxyzáéíóúü"

veces = {}
for palabra in texto.lower().replace(",", "").replace(".", "").split():
    veces[palabra] = veces.get(palabra, 0) + 1

def a_un_cambio(palabra):
    salen = set()
    for i in range(len(palabra) + 1):
        antes, luego = palabra[:i], palabra[i:]
        salen.add(antes + luego[1:])                           # quitar
        salen.add(antes + luego[1:2] + luego[:1] + luego[2:])  # dos al revés
        for letra in letras:
            salen.add(antes + letra + luego)                   # meter
            salen.add(antes + letra + luego[1:])               # cambiar
    salen.discard(palabra)
    return salen

def corrige(palabra):
    if palabra in veces:
        return palabra
    existen = sorted([p for p in a_un_cambio(palabra) if p in veces])
    return max(existen, key=veces.get, default="no sé")

for palabra in ["vaca", "hidalog", "rocin", "noces", "baca", "tren"]:
    print(palabra, "→", corrige(palabra))
