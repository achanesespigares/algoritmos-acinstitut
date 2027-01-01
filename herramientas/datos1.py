#!/usr/bin/env python3
"""Los datos de la parte I (capítulos 1 a 4). Como en datos.py, todo sale de ejecutar los programas.

    python3 herramientas/datos1.py
"""
import itertools, json, math, sys
from functools import lru_cache
from datos import guarda, lee
coma = lambda x: f"{x:g}".replace(".", ",")
corta = lambda f: lee(f"programas/{f}.py").split("\n\nprint")[0]

# --- Capítulo 1: cuatro maneras de entender «quién ha mejorado más»
NOTAS = {}; exec(lee("programas/01/mejora.py").split("\n\ndef")[0], {}, NOTAS); NOTAS = NOTAS["notas"]
REGLAS = [("final", "De la primera a la última", lambda n: n[-1] - n[0], lambda n: f"{coma(n[-1])} − {coma(n[0])}"),
          ("salto", "El mayor salto de un examen al siguiente", lambda n: max(b - a for a, b in zip(n, n[1:])), lambda n: "{1} − {0}".format(*map(coma, max(zip(n, n[1:]), key=lambda p: p[1] - p[0])))),
          ("mitades", "La media de los dos últimos, menos la de los dos primeros", lambda n: sum(n[2:]) / 2 - sum(n[:2]) / 2, lambda n: f"{coma(sum(n[2:]) / 2)} − {coma(sum(n[:2]) / 2)}"),
          ("veces", "Por cuánto se ha multiplicado la nota", lambda n: n[-1] / n[0], lambda n: f"{coma(n[-1])} : {coma(n[0])}")]
def mejora():
    sal = []
    for k, frase, f, cuenta in REGLAS:
        v = [f(n) for n in NOTAS.values()]; assert v.count(max(v)) == 1
        sal.append(dict(id=k, frase=frase, cuentas=[cuenta(n) for n in NOTAS.values()], valores=[round(x, 2) for x in v], gana=v.index(max(v))))
    return dict(alumnos=[dict(nombre=k, notas=n) for k, n in NOTAS.items()], reglas=sal)

# --- Pasos: líneas que se ejecutan en una llamada, contadas de verdad
def pasos(f, funcion, *datos, cambia=lambda t: t):
    esp, k = {}, [0]; exec(compile(cambia(corta(f)), "<libro>", "exec"), esp)
    def mira(marco, que, _):
        if marco.f_code.co_filename != "<libro>": return None
        if que == "line": k[0] += 1
        return mira
    sys.settrace(mira)
    try: esp[funcion](*datos)
    finally: sys.settrace(None)
    return k[0]
# Las mismas cuentas que hace widgets/crece.mjs: el peor caso, cuando no hay ninguno repetido o lo que se busca no está
FORMULAS = {"mitades": lambda n: 5 * n.bit_length() + 4, "apuntar": lambda n: 3 * n + 3, "parejas": lambda n: n * n + n + 2, "grupos": lambda n: 2 ** (n + 1) + 3}
DE_VERDAD = {"mitades": lambda n: pasos("02/mitades", "esta", n, range(n)), "apuntar": lambda n: pasos("02/apuntar", "repetido", range(n)), "parejas": lambda n: pasos("02/parejas", "repetido", range(n)), "grupos": lambda n: pasos("02/grupos", "grupos", n)}
def por_dentro(n, lista):
    """Cuántas veces se comparan dos números dentro de «x in vistos», con un conjunto o con una lista."""
    class Num:
        c = 0
        def __init__(s, v): s.v = v
        def __eq__(s, o): Num.c += 1; return s.v == o.v
        def __hash__(s): return hash(s.v)
    t = corta("02/apuntar"); t = t.replace("set()", "[]").replace(".add(", ".append(") if lista else t; e = {}; exec(t, e); e["repetido"]([Num(i) for i in range(n)]); return Num.c

# --- Capítulo 4: la promesa, el tablero y Collatz
def promesa(lista, mal=False):
    """Cada vuelta de «maximo», con lo que promete: mayor es el más grande de los mirados. «mal» es la versión que empieza en 0."""
    mayor = 0 if mal else lista[0]; P = [dict(k=0, mayor=mayor, cumple=None)]
    for k, x in enumerate(lista, 1): cambia = x > mayor; mayor = x if cambia else mayor; P.append(dict(k=k, mayor=mayor, cambia=cambia, cumple=mayor == max(lista[:k])))
    return dict(lista=lista, inicio="0" if mal else "lista[0]", pasos=P, es=max(lista))
def tablero(n, quita=()):
    """(maneras de cubrirlo con fichas de dominó, intentos de un programa que las prueba todas, fichas que llega a poner)"""
    todo = sum(1 << i * n + j for i in range(n) for j in range(n) if (i, j) not in quita)
    @lru_cache(None)
    def f(libre):
        if not libre: return 1, 1, 0
        p = (libre & -libre).bit_length() - 1; i, j = divmod(p, n); t, k, m = 0, 1, 0; r = libre & ~(1 << p)
        for cabe, q in ((j + 1 < n, p + 1), (i + 1 < n, p + n)):
            if cabe and r >> q & 1: a, b, c = f(r & ~(1 << q)); t += a; k += b; m = max(m, c + 1)
        return t, k, m
    return f(todo)
def collatz(n):
    v = [n]
    while n != 1: n = n // 2 if n % 2 == 0 else 3 * n + 1; v.append(n)
    return v
def pell(d):
    """El primer n (n > 0) para el que d·n² + 1 es un cuadrado, y su raíz. Lo da la fracción continua de la raíz de d, sin ir probando."""
    a0 = math.isqrt(d); m, q, a = 0, 1, a0; p1, p, n1, n = 1, a0, 0, 1
    while p * p != d * n * n + 1: m = q * a - m; q = (d - m * m) // q; a = (a0 + m) // q; p1, p, n1, n = p, a * p + p1, n, a * n + n1
    return n, p
cuadrado = lambda v: math.isqrt(v) ** 2 == v
primo = lambda n: n > 1 and all(n % k for k in range(2, math.isqrt(n) + 1))

def juez(veces=4000):
    """En cuántos intentos tarda en fallar la idea rápida del capítulo 3, repetido muchas veces."""
    import random; e = {}; exec(lee("programas/03/juez.py").split("\n\nfor intento")[0], e); sal = []
    for s in range(veces):
        z = random.Random(s); k = 1
        while (lambda l: e["rapido"](l) == e["lento"](l))([z.randint(-9, 20) for _ in range(4)]): k += 1
        sal.append(k)
    return sal

TALLER = {"01": {"mejora": "¿Quién ha mejorado más?"}, "02": {"parejas": "Todas las parejas", "apuntar": "Apuntar lo visto", "mitades": "Por mitades"}, "03": {"candado": "El candado", "reparto": "Las cajas", "juez": "El juez"}, "04": {"promesa": "La promesa"}}
def taller(cap):
    espacio = {}; exec(lee("widgets/taller.mjs").split("String.raw`")[1].split("`;")[0], espacio); cod = lambda k: lee(f"programas/{cap}/{k}.py").rstrip("\n")
    return {k: dict(nombre=v, codigo=cod(k), visto=espacio["ejecuta"](cod(k))) for k, v in TALLER[cap].items()}
DATOS = {"datos/01/mejora.json": mejora, "datos/04/promesa.json": lambda: dict(buena=promesa([3, 7, 2, 9, 4]), mala=promesa([-3, -1, -7], True), suerte=promesa([3, 7, 2, 9, 4], True)), **{f"datos/{c}/taller.json": (lambda c=c: taller(c)) for c in TALLER}}

if __name__ == "__main__":
    for f, h in DATOS.items(): guarda(f, h())
    for k, f in FORMULAS.items(): assert all(f(n) == DE_VERDAD[k](n) for n in ((1, 2, 5, 10) if k == "grupos" else (1, 2, 5, 10, 100))), k
    print({k: v["visto"]["pasos"] for c in TALLER for k, v in taller(c).items()}, [tablero(n, {(0, 0), (n - 1, n - 1)}) for n in (4, 6, 8)])
