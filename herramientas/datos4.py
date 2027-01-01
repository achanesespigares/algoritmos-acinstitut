#!/usr/bin/env python3
"""Los datos de la parte IV (capítulos 17 a 19): la pila y la cola, los cajones que se calculan y el montón.
Como en datos.py, todo sale de ejecutar los programas.

    python3 herramientas/datos4.py
"""
import contextlib, functools, io, itertools, json, math, random, re
from datos import guarda, lee
import datos1
cod = lambda f: lee(f"programas/{f}.py").rstrip("\n")
def parte(f):
    """El programa sin las últimas líneas, las que lo ponen en marcha y escriben el resultado."""
    return re.split(r"\n\n(?=print|for nombre|ficha =|monton =)", cod(f))[0]
def programa(f, *cambios):
    t = parte(f)
    for a, b in cambios: assert a in t, a; t = t.replace(a, b)
    e = {}; exec(compile(t, "<libro>", "exec"), e); return e
pasos = lambda f, funcion, *datos: datos1.pasos(f, funcion, *datos, cambia=lambda _: parte(f))
def corre(f, *cambios):
    """Ejecuta el programa entero, con algún cambio si se pide, y devuelve lo que queda guardado y lo que escribe."""
    t = cod(f)
    for a, b in cambios: assert a in t, a; t = t.replace(a, b)
    e, s = {}, io.StringIO()
    with contextlib.redirect_stdout(s): exec(compile(t, "<libro>", "exec"), e)
    return e, s.getvalue()

# --- Capítulo 17: el último, o el primero
TEXTOS = ["f(x[2])", "([)]", "((a)", "a)(b"]
def cierra(texto):
    """Qué hace el programa con cada letra: la pila que queda, y por qué se para si se para."""
    P, pila, pareja = [], [], programa("17/cierra")["pareja"]
    for i, c in enumerate(texto):
        if c in "([{": pila.append(c); P.append(dict(i=i, que="abre", pila=pila[:]))
        elif c in pareja:
            if not pila: P.append(dict(i=i, que="sobra", pila=[])); break
            a = pila.pop(); P.append(dict(i=i, que="cierra" if a == pareja[c] else "choca", arriba=a, pila=pila[:]))
            if a != pareja[c]: break
        else: P.append(dict(i=i, que="nada", pila=pila[:]))
    else: P.append(dict(i=len(texto), que="bien" if not pila else "falta", pila=pila[:]))
    bien = P[-1]["que"] == "bien"; assert programa("17/cierra")["bien"](texto) is bien
    return dict(texto=texto, bien=bien, pasos=P)
def turnos(llegan, dura, ultimo=False):
    """Una sola ventanilla: a quién atiende, desde cuándo y cuánto ha esperado."""
    t, i, esperan, sale = 0, 0, [], []
    while len(sale) < len(llegan):
        while i < len(llegan) and llegan[i] <= t: esperan.append(i); i += 1
        if not esperan: t = llegan[i]; continue
        k = esperan.pop() if ultimo else esperan.pop(0); sale.append([k, t, t - llegan[k]]); t += dura
    return sale
def salidas(n):
    """Los órdenes en que pueden salir 1, 2… n de una pila si entran en ese orden."""
    S = set()
    def r(entra, pila, fuera):
        if len(fuera) == n: S.add(fuera)
        if entra <= n: r(entra + 1, pila + (entra,), fuera)
        if pila: r(entra, pila[:-1], fuera + pila[-1:])
    r(1, (), ()); return S
GRADOS = eval(cod("17/calor").split("espera(")[2].split(")")[0])
def calor(grados):
    """Día a día: quién espera, a quién se contesta y cuántas comparaciones van."""
    P, pila, faltan, c = [], [], [0] * len(grados), 0
    for hoy in range(len(grados)):
        fuera = []
        while pila:
            c += 1
            if grados[pila[-1]] >= grados[hoy]: break
            d = pila.pop(); faltan[d] = hoy - d; fuera.append(d)
        pila.append(hoy); P.append(dict(hoy=hoy, fuera=fuera, pila=pila[:], faltan=faltan[:], van=c))
    assert faltan == programa("17/calor")["espera"](grados); return dict(grados=grados, pasos=P)
def calor_lento(grados):
    """Las comparaciones si desde cada día se mira hacia delante hasta encontrar uno con más calor."""
    c = 0
    for i in range(len(grados)):
        for j in range(i + 1, len(grados)):
            c += 1
            if grados[j] > grados[i]: break
    return c
def dos_pilas(ordenes):
    """Una cola hecha con dos pilas. Devuelve lo que sale y cuántas veces se mete o se saca algo de una pila."""
    a, b, sale, n = [], [], [], 0
    for o in ordenes:
        if o is not None: a.append(o); n += 1
        else:
            if not b:
                while a: b.append(a.pop()); n += 2
            sale.append(b.pop()); n += 1
    return sale, n

# --- Capítulo 18: ir directo
letra = lambda c: ord(c) - 96      # a vale 1, b vale 2… z vale 26
def cajon(palabra, cuantos, regla="suma"):
    """El cajón de una palabra: sumando sus letras, o multiplicando por 37 antes de sumar cada una."""
    return (sum(map(letra, palabra)) if regla == "suma" else functools.reduce(lambda s, c: s * 37 + letra(c), palabra, 0)) % cuantos
def choque(n, dias=365):
    """La probabilidad de que, entre n personas, dos cumplan años el mismo día."""
    return 1 - math.prod((dias - i) / dias for i in range(n))
def nombres(n):
    """n nombres inventados, al azar pero siempre los mismos: cuatro sílabas cada uno, y ninguno repetido. Son los de llena.mjs."""
    x, S = 18, {}
    while len(S) < n:
        p = ""
        for t in ("bcdfglmnprstvz", "aeiou") * 4: x = x * 48271 % 2147483647; p += t[x % len(t)]
        S[p] = None
    return list(S)
def llena(n, doblar):
    """n nombres en cajones. Con ocho siempre, o doblándolos cuando hay más palabras que cajones."""
    k = 8
    if doblar:
        while n > k: k *= 2
    C = [0] * k; REGLA["cajones"] = range(k)
    for p in nombres(n): C[REGLA["cajon"](p)] += 1
    return dict(cajones=k, reparto=C, media=sum(c * (c + 1) // 2 for c in C) / n, peor=max(C))
REGLA = programa("18/cajones")      # la regla es la de «cajones.py», con los cajones que se pidan
mudanzas = lambda n, k=8: sum(k * 2 ** j for j in range(60) if k * 2 ** j < n)      # palabras que se cambian de cajón al ir doblando

# --- Capítulo 19: siempre el más urgente
class N(int):
    """Un número que apunta cuántas veces se compara."""
    veces = 0
    def __lt__(s, o): N.veces += 1; return int(s) < int(o)
    def __le__(s, o): N.veces += 1; return int(s) <= int(o)
    __hash__ = int.__hash__
def compara(hace, *datos): N.veces = 0; r = hace(*datos); return N.veces, r
MO = programa("19/monton")
def uno_a_uno(l): m = []; [MO["mete"](m, N(x)) for x in l]; return m
def de_golpe(l):
    """Montarlo de una vez: se hunde cada uno, empezando por el último que tiene a alguien debajo."""
    m = [N(x) for x in l]
    for i in range(len(m) // 2 - 1, -1, -1):
        while 2 * i + 1 < len(m):
            h = 2 * i + 1
            if h + 1 < len(m) and m[h + 1] < m[h]: h += 1
            if m[i] <= m[h]: break
            m[i], m[h] = m[h], m[i]; i = h
    return m
es_monton = lambda m: all(int(m[(i - 1) // 2]) <= int(m[i]) for i in range(1, len(m)))
def ordena(l):
    m = [N(x) for x in l]; m = de_golpe(m); return [int(MO["saca"](m)) for _ in range(len(l))]
sube_max = lambda n: math.floor(math.log2(n))      # comparaciones al meter el que hace n, como mucho
baja_max = lambda n: 2 * math.floor(math.log2(n - 1)) if n > 1 else 0      # comparaciones al sacar uno de n, como mucho
entran = lambda n, k: k + k * (sum(1 / j for j in range(k + 1, n + 1)))      # cuántos entran en los k mejores, de media
def podio(numeros, k=3):
    """Uno a uno: entra si gana al peor de los mejores."""
    P, M = [], []
    for x in numeros:
        sale, dentro = None, len(M) < k or x > min(M)
        if dentro:
            if len(M) == k: sale = min(M); M.remove(sale)
            M.append(x)
        P.append(dict(x=x, entra=dentro, sale=sale, mejores=sorted(M)))
    return dict(k=k, numeros=numeros, pasos=P)
PUNTOS = [41, 67, 23, 58, 35, 72, 19, 64, 70, 12, 88, 55]

TALLER = {"17": {"cierra": "Los paréntesis", "cola": "La cola", "calor": "El calor"}, "18": {"cajones": "Los cajones", "pareja": "El vale", "cuenta": "Contar palabras", "perdida": "La ficha perdida"}, "19": {"monton": "El montón", "diez": "Los diez mejores", "cambia": "La grieta"}}
def taller(cap):
    e = {}; exec(lee("widgets/taller.mjs").split("String.raw`")[1].split("`;")[0], e)
    return {k: dict(nombre=v, codigo=cod(f"{cap}/{k}"), visto=e["ejecuta"](cod(f"{cap}/{k}"))) for k, v in TALLER[cap].items()}
DATOS = {"datos/17/cierra.json": lambda: [cierra(t) for t in TEXTOS], "datos/17/calor.json": lambda: calor(GRADOS), "datos/19/podio.json": lambda: podio(PUNTOS), **{f"datos/{c}/taller.json": (lambda c=c: taller(c)) for c in TALLER}}

if __name__ == "__main__":
    for f, h in DATOS.items(): guarda(f, h())
    print("cierra", [(t, cierra(t)["bien"], len(cierra(t)["pasos"])) for t in TEXTOS], "turnos", [(sum(x[2] for x in turnos(range(6), 3, u)) / 6, max(x[2] for x in turnos(range(6), 3, u))) for u in (False, True)], "salidas", len(salidas(3)), len(salidas(4)))
    print("calor", programa("17/calor")["espera"](GRADOS), calor(GRADOS)["pasos"][-1]["van"], calor_lento(GRADOS), calor(list(range(1000, 0, -1)))["pasos"][-1]["van"], calor_lento(list(range(1000, 0, -1))), "dos pilas", dos_pilas([1, 2, 3, None, 4, None, None, None]))
    print("cajones", {p: (cajon(p, 10), cajon(p, 10, "por37")) for p in ("saco", "caso", "cosa", "asco", "ocas", "sol", "los", "luna", "tren", "mar", "pan")}, "choque", {n: round(100 * choque(n), 1) for n in (10, 22, 23, 30, 57)})
    print("llena", {n: [(r["cajones"], round(r["media"], 2), r["peor"]) for r in (llena(n, False), llena(n, True))] for n in (8, 64, 512, 1000, 4096)}, "mudanzas", mudanzas(1000), mudanzas(10 ** 6))
    az = random.Random(19); l = az.sample(range(10 ** 6), 1000); print("montón", compara(uno_a_uno, l)[0], compara(de_golpe, l)[0], compara(uno_a_uno, range(1000, 0, -1))[0], compara(de_golpe, range(1000, 0, -1))[0], compara(ordena, l)[0], [(n, sube_max(n), baja_max(n)) for n in (7, 1000, 10 ** 6)], [round(entran(n, 10), 1) for n in (1000, 10 ** 4, 10 ** 6)])
    print("podio", sum(p["entra"] for p in podio(PUNTOS)["pasos"]), podio(PUNTOS)["pasos"][-1]["mejores"]); print({f"{c}/{k}": (v["visto"]["pasos"], v["visto"]["dicho"][:80]) for c in TALLER for k, v in taller(c).items()})
