#!/usr/bin/env python3
"""Los datos de la parte II (capítulos 5 a 9): buscar y ordenar. Como en datos.py, todo sale de ejecutar los programas.

    python3 herramientas/datos2.py
"""
import json, math, random, sys
from datos import guarda, lee, traza
import datos1
corta = lambda f: lee(f"programas/{f}.py").split("\n\nprint")[0].split("\n\nmano =")[0].split("\n\nsocios =")[0]
def programa(f): e = {}; exec(compile(corta(f), "<libro>", "exec"), e); return e
def pasos(f, funcion, *datos): return datos1.pasos(f, funcion, *datos, cambia=lambda _: corta(f))

# --- Capítulo 5: por mitades
SOCIOS = eval(lee("programas/05/busca.py").split("socios = ")[1].split("\n")[0])
def miradas(x, lista):
    """Lo que se mira al buscar x: las dos marcas, el sitio del medio y qué pasa con él."""
    P, sale = traza(corta("05/busca"), "busca", x, lista); cod = corta("05/busca").split("\n"); v = []
    for n, g in P:
        if cod[n - 1].strip().startswith("m ="): y = lista[g["m"]]; v.append(dict(a=g["a"], b=g["b"], m=g["m"], es="ese" if y == x else "menor" if y < x else "mayor"))
    return v, sale
def marcas():
    sal = []
    for x in (73, 30, 41, 3): v, s = miradas(x, SOCIOS); sal.append(dict(x=x, pasos=v, sale=s))
    return dict(lista=SOCIOS, casos=sal)
GRUPOS, DIAS = eval(lee("programas/05/frontera.py").split("grupos = ")[1].split("\n")[0]), 10
def desordenada(veces=10000):
    """De los 15 socios, cuántos encuentra la búsqueda por mitades si la lista está barajada."""
    r, busca, sal = random.Random(5), programa("05/busca")["busca"], []
    for _ in range(veces): l = SOCIOS[:]; r.shuffle(l); sal.append(sum(busca(x, l) is not None for x in l))
    return sal

# --- Capítulo 6: las cartas
cruces = lambda l: sum(l[i] > l[j] for i in range(len(l)) for j in range(i + 1, len(l)))
MANO = eval(lee("programas/06/cartas.py").split("mano = ")[1].split("\n")[0])
CARTAS = lambda n, c: 5 * n - 4 + 3 * c          # los pasos, con n cartas y c cruces
CARTAS_MEDIA = lambda n: 5 * n - 4 + 3 * n * (n - 1) / 4      # al azar, la mitad de las parejas están cruzadas
CARTAS_PEOR = lambda n: CARTAS(n, n * (n - 1) // 2)

# --- Capítulo 7: mezclar
def comparaciones(lista):
    """Cuántas comparaciones hace «mezcla» al ordenar la lista (lo mismo que el programa, contando las veces que pregunta)."""
    if len(lista) < 2: return lista, 0
    m = len(lista) // 2; (a, x), (b, y) = comparaciones(lista[:m]), comparaciones(lista[m:]); i = j = 0; o = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]: o.append(a[i]); i += 1
        else: o.append(b[j]); j += 1
    return o + a[i:] + b[j:], x + y + i + j
MEZCLA = lambda n, c: 4 * c + 10 * n - 8
def peor(n): k = (n - 1).bit_length(); return n * k - 2 ** k + 1      # las comparaciones de mezclar, como mucho
MEZCLA_PEOR = lambda n: MEZCLA(n, peor(n))
OCHO = [5, 2, 9, 8, 3, 7, 1, 4]
def niveles():
    """Los grupos en cada fila, al partir y al volver mezclando, con las comparaciones de cada mezcla."""
    baja = [[OCHO]]
    while len(baja[-1][0]) > 1: baja.append([t for g in baja[-1] for t in (g[:len(g) // 2], g[len(g) // 2:])])
    f, sube = programa("07/mezcla")["mezcla"], [(baja[-1], [0] * 8)]
    while len(sube[-1][0]) > 1:
        g, hay, c = sube[-1][0], [], []
        for a, b in zip(g[::2], g[1::2]):
            t = f(a, b); hay.append(t); c.append(comparaciones_de(a, b))
        sube.append((hay, c))
    return dict(baja=baja, sube=[dict(grupos=g, comparaciones=c) for g, c in sube[1:]])
def comparaciones_de(a, b):
    i = j = 0
    while i < len(a) and j < len(b): i, j = (i + 1, j) if a[i] <= b[j] else (i, j + 1)
    return i + j
def cuando(hasta=60, veces=2000):
    """Los pasos, de media, de las dos maneras de ordenar, con listas al azar de 2 a 60 números."""
    r, sal = random.Random(7), []
    for n in range(2, hasta + 1): c = sum(comparaciones(r.sample(range(1000), n))[1] for _ in range(veces)) / veces; sal.append(dict(n=n, cartas=round(CARTAS_MEDIA(n)), mezcla=round(MEZCLA(n, c))))
    return dict(veces=veces, puntos=sal)

# --- Capítulo 8: repartir. Una comparación por cada uno que se mide con el elegido
def reparte(n, r, elige=None):
    """Comparaciones al ordenar n números distintos eligiendo al azar. Solo importa cuántos quedan a cada lado."""
    c, falta = 0, [n]
    while falta:
        k = falta.pop()
        if k > 1: p = r.randrange(k); c += k - 1; falta += [p, k - 1 - p]
    return c
def media(n): return 2 * (n + 1) * sum(1 / k for k in range(1, n + 1)) - 4 * n
def azar(n=100, veces=10000, ancho=20):
    r = random.Random(8); v = [reparte(n, r) for _ in range(veces)]; a = min(v) // ancho * ancho; B = [0] * ((max(v) - a) // ancho + 1)
    for x in v: B[(x - a) // ancho] += 1
    return dict(n=n, veces=veces, ancho=ancho, desde=a, barras=B, menos=min(v), mas=max(v), media=round(sum(v) / veces), peor=n * (n - 1) // 2)

# --- Capítulo 9: el límite, los cajones y las cifras
def minimo(n):
    """Las preguntas de sí o no que hacen falta para distinguir todos los órdenes de n cosas."""
    k, f = 0, math.factorial(n)
    while 2 ** k < f: k += 1
    return k
def minimo_grande(n): return math.ceil(math.lgamma(n + 1) / math.log(2))
def con_las_justas(n):
    """Las comparaciones que bastan para ordenar n cosas en el peor caso, probando todas las maneras de preguntar."""
    import itertools; from functools import lru_cache
    todos = tuple(itertools.permutations(range(n))); parejas = list(itertools.combinations(range(n), 2)); antes = [sum(1 << k for k, o in enumerate(todos) if o.index(a) < o.index(b)) for a, b in parejas]
    @lru_cache(None)
    def basta(quedan, q):
        c = quedan.bit_count()
        if c == 1: return True
        if 2 ** q < c: return False
        for s in antes:
            x = quedan & s; y = quedan & ~s
            if x and y and max(x.bit_count(), y.bit_count()) <= 2 ** (q - 1) and basta(x, q - 1) and basta(y, q - 1): return True
        return False
    q = minimo(n)
    while not basta((1 << len(todos)) - 1, q): q += 1
    return q
TRES = eval(lee("programas/09/cifras.py").split("ordena(")[2].split("], ")[0] + "]")
def cifras():
    f, v, P = programa("09/cifras")["ordena"], TRES, []
    for c in range(3):
        cajones = [[n for n in v if n // 10 ** c % 10 == d] for d in range(10)]; v = [n for k in cajones for n in k]; assert v == f(TRES, c + 1); P.append(dict(cajones=cajones, queda=v))
    return dict(lista=TRES, pasadas=P)

TALLER = {"05": {"busca": "Buscar", "frontera": "La frontera"}, "06": {"cartas": "Las cartas"}, "07": {"mezcla": "Mezclar"}, "08": {"reparte": "Repartir"}, "09": {"cajones": "Cajones", "cifras": "Por cifras"}}
def taller(cap):
    e = {}; exec(lee("widgets/taller.mjs").split("String.raw`")[1].split("`;")[0], e); cod = lambda k: lee(f"programas/{cap}/{k}.py").rstrip("\n")
    return {k: dict(nombre=v, codigo=cod(k), visto=e["ejecuta"](cod(k))) for k, v in TALLER[cap].items()}
DATOS = {"datos/05/marcas.json": marcas, "datos/07/niveles.json": niveles, "datos/07/cuando.json": cuando, "datos/08/azar.json": azar, "datos/09/cifras.json": cifras, **{f"datos/{c}/taller.json": (lambda c=c: taller(c)) for c in TALLER}}

if __name__ == "__main__":
    for f, h in DATOS.items(): guarda(f, h())
    d = desordenada(); A = azar(); print("barajada:", sum(d) / len(d), min(d), max(d)); print({k: v for k, v in A.items() if k != "barras"}, len(A["barras"]), media(100))
    print("cruces de la mano:", cruces(MANO), CARTAS(6, cruces(MANO)), pasos("06/cartas", "ordena", MANO[:])); print({k: v["visto"]["pasos"] for c in TALLER for k, v in taller(c).items()})
    print([(x["n"], x["cartas"], x["mezcla"]) for x in cuando()["puntos"] if 20 <= x["n"] <= 32]); print([(n, minimo(n), con_las_justas(n)) for n in (2, 3, 4, 5)])
