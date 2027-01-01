#!/usr/bin/env python3
"""Los datos de la parte III (capítulos 10 a 13, 15 y 16): partir, dos dedos, volver atrás, podar, apuntar y rellenar la tabla.
Como en datos.py, todo sale de ejecutar los programas.

    python3 herramientas/datos3.py
"""
import functools, itertools, json, math, random, re, sys
from datos import guarda, lee
import datos1
cod = lambda f: lee(f"programas/{f}.py").rstrip("\n")
def parte(f):
    """El programa sin las últimas líneas, las que lo ponen en marcha y escriben el resultado."""
    return re.split(r"\n\n(?=(?:print|mueve|precios|km|puestas|soluciones|cosas|busca)\b)", cod(f) if not f.startswith("13/") else "\n\n" + cod(f))[0 if not f.startswith("13/") else 1]
def programa(f): e = {}; exec(compile(parte(f), "<libro>", "exec"), e); return e
pasos = lambda f, funcion, *datos, cambia=lambda t: t: datos1.pasos(f, funcion, *datos, cambia=lambda _: cambia(parte(f)))
def corre(f, *cambios):
    """Ejecuta el programa entero, con algún cambio si se pide, y devuelve lo que queda guardado al acabar."""
    import contextlib, io; t = cod(f)
    for a, b in cambios: assert a in t, a; t = t.replace(a, b)
    e, s = {}, io.StringIO()
    with contextlib.redirect_stdout(s): exec(compile(t, "<libro>", "exec"), e)
    return e, s.getvalue()

# --- Capítulo 10: partir y juntar
def torre(n):
    """Los movimientos que escribe el programa, como parejas de postes."""
    import contextlib, io; s = io.StringIO()
    with contextlib.redirect_stdout(s): programa("10/torre")["mueve"](n, 0, 2, 1)
    return [[int(x[0]), int(x[-1])] for x in s.getvalue().split("\n") if x]
class Cuenta:
    """Un número que apunta cuántas veces se multiplica."""
    veces = 0
    def __init__(s, v): s.v = v
    def __mul__(s, o): Cuenta.veces += 1; return Cuenta(s.v * o.v)
def multiplica(n):
    """Las multiplicaciones que hace «potencia» para llegar al exponente n, y lo que sale."""
    e = {"Cuenta": Cuenta}; exec(parte("10/potencia").replace("return 1", "return Cuenta(1)"), e); Cuenta.veces = 0; r = e["potencia"](Cuenta(3), n); return Cuenta.veces, r.v
def llamadas(n, veces=1):
    """Cuántas veces se llama a la función si cada llamada hace «veces» llamadas con la mitad."""
    return 1 if n == 0 else 1 + veces * llamadas(n // 2, veces)
def trozos(n, k, menos=False):
    """Los trozos de cada fila al partir n cosas en k trozos, de la mitad o de una menos, hasta llegar a una sola cosa."""
    f = [1]
    while n > 1: n = n - 1 if menos else n // 2; f.append(f[-1] * k)
    return f
def productos(f, a, b):
    """Los productos de una cifra por otra que hace «producto» (los que no parten más)."""
    e, k = programa(f), [0]
    class N(int): pass
    def p(a, b):
        if a < 10 or b < 10: k[0] += 1; return a * b
        m = max(len(str(a)), len(str(b))) // 2; (a1, a0), (b1, b0) = divmod(a, 10 ** m), divmod(b, 10 ** m); x, y = p(a1, b1), p(a0, b0); return x * 10 ** (2 * m) + (p(a1 + a0, b1 + b0) - x - y) * 10 ** m + y
    r = p(a, b); assert r == a * b == e["producto"](a, b); return k[0]

# --- Capítulo 11: dos dedos
PRECIOS = eval(cod("11/pareja").split("precios = ")[1].split("\n")[0]); KM = eval(cod("11/ventana").split("km = ")[1].split("\n")[0]); DURAN = eval(cod("11/racha").split("racha(")[2].split("], ")[0] + "]")
def sumas(precios, vale):
    """Las sumas que hace «pareja», en orden: los dos sitios y lo que pasa."""
    i, j, v = 0, len(precios) - 1, []
    while i < j:
        s = precios[i] + precios[j]; v.append([i, j])
        if s == vale: return v
        i, j = (i + 1, j) if s < vale else (i, j - 1)
    return v
def mira_racha(duran=None, cabe=15):
    """Lo que pasa en la ventana: entra una canción, sale otra o se mide."""
    duran = duran or DURAN; c = parte("11/racha"); L = c.split("\n"); e, v, antes = {}, [], [None]; exec(compile(c, "<libro>", "exec"), e)
    def mira(m, que, _):
        if m.f_code.co_filename != "<libro>": return None
        if que in ("line", "return") and antes[0]:
            t, g = L[antes[0] - 1].strip(), m.f_locals
            if t == "suma = suma + duran[b]": v.append(dict(que="entra", a=g["a"], b=g["b"], suma=g["suma"], mejor=g["mejor"]))
            elif t == "a = a + 1": v.append(dict(que="sale", a=g["a"], b=g["b"], suma=g["suma"], mejor=g["mejor"]))
            elif t.startswith("mejor = max"): v[-1]["mejor"] = g["mejor"]
        antes[0] = m.f_lineno if que == "line" else None; return mira
    sys.settrace(mira)
    try: r = e["racha"](duran, cabe)
    finally: sys.settrace(None)
    return dict(duran=duran, cabe=cabe, pasos=v, sale=r)
def racha_lenta(duran, cabe): return max([b - a for a in range(len(duran)) for b in range(a + 1, len(duran) + 1) if sum(duran[a:b]) <= cabe] or [0])

# --- Capítulo 12: volver atrás
def reinas(n, todas=False):
    """Cuántos tableros a medias se miran, cuántas casillas se prueban y qué sale."""
    k, e = dict(tableros=0, pruebas=0), {}; c = parte("12/todas" if todas else "12/reinas").replace("N = 6", f"N = {n}"); exec(compile(c, "<libro>", "exec"), e); cabe, f = e["cabe"], e["busca" if todas else "coloca"]
    def cabe2(p, x): k["pruebas"] += 1; return cabe(p, x)
    def f2(p): k["tableros"] += 1; return f(p)
    e["cabe"], e["busca" if todas else "coloca"], e["soluciones"] = cabe2, f2, []; p = []; f2(p); k["sale"] = len(e["soluciones"]) if todas else p; return k
def ramas(n=4):
    """Lo que hace «coloca» con n reinas: pone una, o la quita."""
    v, e = [], {}; c = parte("12/reinas").replace("N = 6", f"N = {n}"); exec(compile(c, "<libro>", "exec"), e)
    class L(list):
        def append(s, x): list.append(s, x); v.append(dict(que="pone", tablero=list(s)))
        def pop(s): x = list.pop(s); v.append(dict(que="quita", tablero=list(s), era=x)); return x
    p = L(); e["coloca"](p); return dict(n=n, pasos=v, sale=list(p))
SUDOKU = eval(cod("12/sudoku").split("tablero = ")[1].split("\n\ndef")[0])
def sudoku():
    """Cada número que se escribe y cada uno que se borra, en orden."""
    v, e = [], {}
    class F(list):
        def __init__(s, x, f): list.__init__(s, x); s.f = f
        def __setitem__(s, c, n): list.__setitem__(s, c, n); v.append([s.f * 9 + c, n])
    exec(compile(cod("12/sudoku").split("\n\nprint")[0], "<libro>", "exec"), e); e["tablero"][:] = [F(x, f) for f, x in enumerate(e["tablero"])]; assert e["resuelve"]()
    return dict(tablero=SUDOKU, pasos=v, final=[list(x) for x in e["tablero"]])

# --- Capítulo 13: podar
SITIOS = [(9, 11), (10, 2), (19, 6), (14, 10), (7, 7)]; KMS = eval(cod("13/recados").split("km = ")[1].split("\nmejor")[0])
lejos = lambda P: [[round(math.dist(a, b)) for b in P] for a in P]
def recados(km, poda=0, cerca=False, factor=1.0, entrar=None):
    """Busca el recorrido más corto. poda: 0, ninguna; 1, si ya me paso; 2, contando también lo que falta. Devuelve lo que mira, en orden."""
    n = len(km); entrar = entrar or [min(x for x in f if x > 0) for f in km]; s = dict(mejor=999, miradas=0, ruta=None, pasos=[])
    def busca(ruta, llevo):
        s["miradas"] += 1
        if len(ruta) == n:
            t = llevo + km[ruta[-1]][0]; s["pasos"].append([ruta[1:], "fin", t])
            if t < s["mejor"]: s["mejor"], s["ruta"] = t, ruta[1:]
            return
        s["pasos"].append([ruta[1:], "va", llevo]); q = [x for x in range(1, n) if x not in ruta]
        if cerca: q.sort(key=lambda x: km[ruta[-1]][x])
        for x in q:
            t = llevo + km[ruta[-1]][x]; f = (entrar[0] + sum(entrar[y] for y in q if y != x)) * factor if poda == 2 else 0
            if poda and t + f >= s["mejor"]: s["pasos"].append([ruta[1:] + [x], "corta", t, f]); continue
            busca(ruta + [x], t)
    busca([0], 0); return s
MANERAS = [("todo", 0, False), ("paso", 1, False), ("falta", 2, False), ("cerca", 2, True)]
def arbol(): return dict(sitios=SITIOS, km=KMS, maneras={k: {x: y for x, y in recados(KMS, p, c).items()} for k, p, c in MANERAS})
def mapa(n, semilla=13):
    r, P = random.Random(semilla), []
    while len(P) < n + 1:
        p = (r.randrange(100), r.randrange(100))
        if all(math.dist(p, q) >= 12 for q in P): P.append(p)
    return lejos(P)
def con_la_media(veces=1000):
    """En cuántos mapas al azar falla la poda si, en vez de lo que falta como poco, se cuenta lo que falta de media."""
    r, mal = random.Random(31), 0
    for _ in range(veces):
        P = []
        while len(P) < 5:
            p = (r.randrange(1, 20), r.randrange(1, 14))
            if all(math.dist(p, q) >= 4 for q in P): P.append(p)
        K = lejos(P); mal += recados(K, 2, True, entrar=[sum(f) / 4 for f in K])["mejor"] > recados(K)["mejor"]
    return mal
todas = lambda n: sum(math.perm(n, k) for k in range(n + 1))      # recorridos a medias y enteros, sin podar
def tabla(): return [dict(recados=n, todo=todas(n), **{k: recados(mapa(10)[:0] or [f[:n + 1] for f in mapa(10)[:n + 1]], p, c)["miradas"] for k, p, c in MANERAS[1:]}) for n in (4, 6, 8, 10)]
def tres(alfabeta):
    """El tres en raya entero: cuántas posiciones se miran para saber quién gana, sin podar y podando."""
    R = [0b111, 0b111000, 0b111000000, 0b1001001, 0b10010010, 0b100100100, 0b100010001, 0b1010100]; gana = lambda t: any(t & r == r for r in R)
    if not alfabeta:
        @functools.lru_cache(None)
        def f(x, o):
            if gana(o): return -1, 1
            if x | o == 511: return 0, 1
            h = [f(o, x | 1 << i) for i in range(9) if not (x | o) >> i & 1]; return max(-v for v, _ in h), 1 + sum(k for _, k in h)
        return f(0, 0)
    k = [0]
    def g(x, o, a, b):
        k[0] += 1
        if gana(o): return -1
        if x | o == 511: return 0
        m = -2
        for i in range(9):
            if not (x | o) >> i & 1:
                m = max(m, -g(o, x | 1 << i, -b, -max(a, m)))
                if m >= b: break
        return m
    return g(0, 0, -2, 2), k[0]

# --- Capítulo 15: no calcularlo dos veces
maneras = lambda n: functools.reduce(lambda p, _: (p[1], p[0] + p[1]), range(n), (1, 1))[0]
preguntas = lambda n: 2 * maneras(n) - 1      # cuántas veces se llama a «maneras» sin apuntar nada
ESCALERA = lambda n: 2 * preguntas(n)      # dos líneas por llamada
def doble_mal(n):
    """Subir sin dar dos saltos de dos seguidos, apuntando solo el peldaño (mal) y apuntando también el salto anterior (bien)."""
    def hace(clave):
        sabe = {}
        def f(n, doble):
            if n < 0: return 0
            if n == 0: return 1
            if clave(n, doble) not in sabe: sabe[clave(n, doble)] = f(n - 1, False) + (0 if doble else f(n - 2, True))
            return sabe[clave(n, doble)]
        return f
    return hace(lambda n, d: n)(n, False), hace(lambda n, d: (n, d))(n, False)
def doble_a_mano(n): return sum(sum(s) == n and all(not (a == b == 2) for a, b in zip(s, s[1:])) for k in range(n + 1) for s in itertools.product((1, 2), repeat=k))
def caminos(filas, columnas, obras=()):
    t = [[0] * columnas for _ in range(filas)]
    for f in range(filas):
        for c in range(columnas): t[f][c] = 0 if (f, c) in obras else 1 if f == c == 0 else (t[f - 1][c] if f else 0) + (t[f][c - 1] if c else 0)
    return t

# --- Capítulo 16: rellenar la tabla
COSAS = eval(cod("16/mochila").split("cosas = ")[1].split("\n")[0])
def mochila(): e, _ = corre("16/mochila"); return dict(cosas=COSAS, cabe=10, tabla=e["tabla"])
def grupos(cosas, cabe):
    """Lo más que se puede llevar, probando todos los grupos."""
    return max((sum(c[2] for c in g), [c[0] for c in g]) for k in range(len(cosas) + 1) for g in itertools.combinations(cosas, k) if sum(c[1] for c in g) <= cabe)
def una_fila(cosas, cabe, alreves=True):
    e = {}; exec(parte("16/fila") if alreves else parte("16/fila").replace("reversed(range(pesa, cabe + 1))", "range(pesa, cabe + 1)"), e); return e["mochila"](cosas, cabe)

TALLER = {"10": {"torre": "La torre", "potencia": "La potencia", "producto": "Multiplicar"}, "11": {"pareja": "El vale", "ventana": "La semana", "racha": "Las canciones"}, "12": {"reinas": "Una manera", "todas": "Todas", "sudoku": "Sudoku"},
          "13": {"recados": "Mirarlo todo", "poda": "Si ya me paso", "optimista": "Contando lo que falta"}, "15": {"escalera": "Sin apuntar", "apuntada": "Apuntando", "monedas": "Las monedas"}, "16": {"mochila": "La tabla", "fila": "Una sola fila", "palabras": "Dos palabras"}}
def taller(cap):
    e = {}; exec(lee("widgets/taller.mjs").split("String.raw`")[1].split("`;")[0], e)
    return {k: dict(nombre=v, codigo=cod(f"{cap}/{k}"), visto=e["ejecuta"](cod(f"{cap}/{k}"))) for k, v in TALLER[cap].items()}
DATOS = {"datos/10/torre.json": lambda: {str(n): torre(n) for n in (3, 4, 5)}, "datos/11/racha.json": mira_racha, "datos/12/ramas.json": ramas, "datos/12/sudoku.json": sudoku, "datos/13/arbol.json": arbol, "datos/13/tabla.json": tabla, "datos/16/mochila.json": mochila,
         **{f"datos/{c}/taller.json": (lambda c=c: taller(c)) for c in TALLER}}

if __name__ == "__main__":
    for f, h in DATOS.items(): guarda(f, h())
    print("torre", [len(torre(n)) for n in (3, 4, 5, 8)], "potencia", [(n, multiplica(n)[0], llamadas(n), llamadas(n, 2)) for n in (13, 100, 1000)], "trozos", [(k, sum(trozos(16, k)), sum(trozos(32, k))) for k in (1, 2, 3, 4)], sum(trozos(8, 2, True)))
    print("productos", productos("10/producto", 47, 86), productos("10/producto", 12345678, 87654321), "sumas", [len(sumas(PRECIOS, v)) for v in (28, 32)], mira_racha()["sale"], len(mira_racha()["pasos"]), mira_racha([8, 6, -5, 1], 10)["sale"], racha_lenta([8, 6, -5, 1], 10))
    print("reinas", {n: (reinas(n), reinas(n, True)) for n in (4, 6, 8)}); S = sudoku(); print("sudoku", sum(n > 0 for _, n in S["pasos"]), sum(n == 0 for _, n in S["pasos"]))
    print("recados", {k: (recados(KMS, p, c)["miradas"], recados(KMS, p, c)["mejor"]) for k, p, c in MANERAS}, tabla()); print("tres en raya", tres(False), tres(True))
    print("escalera", {n: (maneras(n), preguntas(n), ESCALERA(n), pasos("15/apuntada", "maneras", n)) for n in (5, 10, 20, 30, 40)}, "monedas", pasos("15/monedas", "mejor", 40)); print("dobles", [(n, *doble_mal(n), doble_a_mano(n)) for n in range(1, 13)]); print("mochila", grupos(COSAS, 10), una_fila(COSAS, 10), una_fila(COSAS, 10, False)); print({f"{c}/{k}": v["visto"]["pasos"] for c in TALLER for k, v in taller(c).items()})
