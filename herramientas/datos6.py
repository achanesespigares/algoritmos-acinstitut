#!/usr/bin/env python3
"""Los datos de la parte VI (capítulos 25 a 27): los problemas difíciles, los recorridos casi perfectos y el azar.
Como en datos.py, todo sale de ejecutar los programas. Las cuentas largas las hacen los propios visualizadores, con Node.

    python3 herramientas/datos6.py
    python3 herramientas/datos6.py --mapas     repite también lo que tarda: los recorridos perfectos (hace falta SciPy)
"""
import heapq, itertools, json, math, pathlib, random, re, subprocess, sys
from datos import guarda, lee
from datos5 import cod, corre, parte, programa
RAIZ = pathlib.Path(__file__).resolve().parent.parent
def nodo(t, *datos):
    """Ejecuta JavaScript que puede usar los visualizadores (en W) y devuelve lo que conteste."""
    c = "const W = {}; for (const n of ['visita','colorea','pico','recados','cajas','hoyos','testigos','baraja']) W[n] = await import('./widgets/' + n + '.mjs'); const D = " + json.dumps(datos) + "; console.log(JSON.stringify((() => { " + t + " })()));"
    return json.loads(subprocess.run(["node", "--input-type=module", "-e", c], cwd=RAIZ, capture_output=True, text=True, check=True).stdout)

# --- Capítulo 25: difíciles de verdad
def suerte(semilla):
    """El mismo azar que en los visualizadores."""
    x = semilla % 2147483646 + 1
    while True: x = x * 48271 % 2147483647; yield x
def inventa(n, parejas, semilla):
    az, V, k = suerte(semilla), [[] for _ in range(n)], 0
    while k < parejas:
        a, b = next(az) % n, next(az) % n
        if a != b and b not in V[a]: V[a].append(b); V[b].append(a); k += 1
    return V
def prueba(V):
    """Lo mismo que «prueba» en pico.mjs: primero el examen con menos turnos libres. Si sale, y cuántas veces pone un turno."""
    n, k = len(V), 0; libres, puesto = [{0, 1, 2} for _ in V], [False] * len(V)
    def sigue(h, u):
        nonlocal k
        if h == n: return True
        x = min((i for i in range(n) if not puesto[i]), key=lambda i: (len(libres[i]), -len(V[i]), i))
        for c in range(min(3, u + 1)):
            if c in libres[x]:
                k += 1; puesto[x] = True; Q = [y for y in V[x] if not puesto[y] and c in libres[y]]
                for y in Q: libres[y].discard(c)
                if all(libres[y] for y in Q) and sigue(h + 1, max(u, c + 1)): return True
                for y in Q: libres[y].add(c)
                puesto[x] = False
        return False
    sys.setrecursionlimit(5000); return sigue(0, 0), k
PAREJAS = list(range(300, 601, 10))
def barras(cuales):
    """De 101 horarios de 200 exámenes: cuántos salen, cuánto cuesta el de en medio, y cuántos pasan de dos millones."""
    return nodo("return D[0].map(p => { const K = []; let s = 0, r = 0; for (let i = 1; i <= 101; i++) { const x = W.pico.prueba(W.pico.inventa(200, p, p * 1000 + i)); if (x.sale === null) r++; else if (x.sale) s++; K.push(x.veces); } K.sort((a, b) => a - b); return [K[50], s, r]; });", cuales)
def pico(): B = barras(PAREJAS); return dict(n=200, veces=101, parejas=PAREJAS, mediana=[b[0] for b in B], salen=[b[1] for b in B], rinde=[b[2] for b in B])
def bolas(vertices, lineas):
    """Todas las vueltas que pisan cada punto una vez y vuelven al principio. Cada una, contada una sola vez."""
    M = {v: [] for v in vertices}
    for a, b in lineas: M[a].append(b); M[b].append(a)
    N = list(M); R = []
    def sigue(c):
        if len(c) == len(N): R.extend([c] if N[0] in M[c[-1]] else []); return
        for y in M[c[-1]]:
            if y not in c: sigue(c + [y])
    sigue([N[0]]); return len(R) // 2

# --- Capítulo 26: casi lo mejor
def mapa(n, semilla, paso=1, desde=4, hasta=96, hueco=7.5):
    a, P = random.Random(semilla), []
    while len(P) < n:
        p = (a.randint(desde, hasta) * paso, a.randint(desde, hasta) * paso)
        if all(math.dist(p, q) >= hueco for q in P): P.append(p)
    return P
CINCUENTA = mapa(50, 7)
largo = lambda P, r: sum(math.dist(P[r[i - 1]], P[r[i]]) for i in range(len(r)))
def vecino(P):
    r, F = [0], set(range(1, len(P)))
    while F: x = min(F, key=lambda y: (math.dist(P[r[-1]], P[y]), y)); r.append(x); F.discard(x)
    return r
def descruza(P, r):
    """Cada vez, el cambio que más quita. Devuelve el recorrido y cuántos cambios ha hecho."""
    n, k, D = len(r), 0, [[math.dist(a, b) for b in P] for a in P]
    while True:
        g, i, j = max(((D[r[i]][r[i + 1]] + D[r[j]][r[(j + 1) % n]] - D[r[i]][r[j]] - D[r[i + 1]][r[(j + 1) % n]], -i, -j) for i in range(n - 1) for j in range(i + 2, n) if i or j < n - 1), default=(0, 0, 0))
        if g < 1e-9: return r, k
        i, j, k = -i, -j, k + 1; r = r[:i + 1] + r[i + 1:j + 1][::-1] + r[j + 1:]
def cable(P):
    """El cable mínimo: los tramos del más corto al más largo, como en el capítulo 24."""
    T = sorted((math.dist(P[a], P[b]), a, b) for a, b in itertools.combinations(range(len(P)), 2)); return sum(t[0] for t in programa("24/cable")["cable"](range(len(P)), T))
def perfecto(P):
    """El recorrido más corto, demostrado: programación entera, prohibiendo los circuitos sueltos que van saliendo."""
    import numpy as np; from scipy.optimize import Bounds, LinearConstraint, milp; from scipy.sparse import coo_matrix
    n = len(P); E = list(itertools.combinations(range(n), 2)); ix = {e: k for k, e in enumerate(E)}; f, c, lo, hi = [], [], [2] * n, [2] * n
    for k, e in enumerate(E): f += e; c += [k, k]
    while True:
        r = milp(np.array([math.dist(P[a], P[b]) for a, b in E]), constraints=LinearConstraint(coo_matrix((np.ones(len(f)), (f, c)), shape=(len(lo), len(E))).tocsr(), lo, hi), integrality=np.ones(len(E)), bounds=Bounds(0, 1), options={"mip_rel_gap": 0}); assert r.status == 0
        M = {i: [] for i in range(n)}
        for k, (a, b) in enumerate(E):
            if r.x[k] > .5: M[a].append(b); M[b].append(a)
        falta, trozos = set(range(n)), []
        while falta:
            t, q = [], [min(falta)]; falta.discard(q[0])
            while q:
                x = q.pop(); t.append(x)
                for y in M[x]:
                    if y in falta: falta.discard(y); q.append(y)
            trozos.append(t)
        if len(trozos) == 1:
            t = [0, M[0][0]]
            while len(t) < n: t.append(next(y for y in M[t[-1]] if y != t[-2]))
            return t
        for t in trozos: k = len(lo); z = [ix[e] for e in itertools.combinations(sorted(t), 2)]; f += [k] * len(z); c += z; lo.append(0); hi.append(len(t) - 1)
def mapas():
    """Treinta mapas de cada tamaño: cuánto mide de más el más cercano, cuánto después de descruzar, y cuántas veces sale el mejor."""
    filas = []
    for n in (10, 20, 50, 100):
        R = []
        for s in range(30):
            a = random.Random(s); P = [(a.randint(3, 97), a.randint(3, 97)) for _ in range(n)]; m = largo(P, perfecto(P)); v = vecino(P); d, _ = descruza(P, v); R.append((largo(P, v) / m - 1, largo(P, d) / m - 1, largo(P, d) < m + 1e-6, cable(P) / m, largo(P, v) / m))
        filas.append(dict(sitios=n, cercano=round(100 * sum(r[0] for r in R) / 30, 1), descruzado=round(100 * sum(r[1] for r in R) / 30, 1), clavados=sum(r[2] for r in R), cable=round(100 * sum(r[3] for r in R) / 30, 1), peor=round(100 * (max(r[4] for r in R) - 1), 1)))
    return dict(mapas=30, filas=filas, recorrido=perfecto(CINCUENTA))

# --- Capítulo 27: el azar
def arranques(veces=1000): return nodo("const P = D[0], az = W.recados.suerte(26), L = []; for (let k = 0; k < D[1]; k++) L.push(W.recados.largo(P, W.recados.descruza(P, W.recados.baraja(P.length, az)).ruta)); return L;", CINCUENTA, veces)
def templados(veces=100): return nodo("const P = D[0], az = W.recados.suerte(27), v = W.recados.vecino(P), L = []; for (let k = 0; k < D[1]; k++) L.push(W.recados.largo(P, W.recados.templa(P, v, az).ruta)); return L;", CINCUENTA, veces)
TERRENO = [66, 54, 40, 31, 29, 35, 46, 58, 66, 67, 62, 53, 46, 43, 46, 54, 62, 66, 64, 53, 38, 23, 14, 12, 19, 30, 42, 50, 52, 48, 42, 39, 40, 48, 60, 71, 78, 77, 68, 54]
empujones = lambda veces=40: nodo("const A = D[0], az = W.recados.suerte(5), b = W.hoyos.fondo(A); let e = 0; for (let r = 0; r < D[1]; r++) A.forEach((_, i) => { const R = W.hoyos.empuja(A, i, az); if (R[R.length - 1] === b) e++; }); return e;", TERRENO, veces)

TALLER = {"25": {"exacta": "La suma exacta", "turnos": "Nueve exámenes", "sudoku": "Un sudoku"}, "26": {"ruta": "Dieciséis recados", "cajas": "Las cajas"}, "27": {"primo": "¿Es primo?", "templa": "Con azar", "baraja": "Las dos maneras"}}
def taller(cap):
    e = {}; exec(lee("widgets/taller.mjs").split("String.raw`")[1].split("`;")[0], e)
    return {k: dict(nombre=v, codigo=cod(f"{cap}/{k}"), visto=e["ejecuta"](cod(f"{cap}/{k}"))) for k, v in TALLER[cap].items()}
DATOS = {f"datos/{c}/taller.json": (lambda c=c: taller(c)) for c in TALLER}
LARGOS = {"datos/25/pico.json": pico, "datos/26/mapas.json": mapas}      # comprobar.py solo repite una parte: enteros tardan

if __name__ == "__main__":
    for f, h in DATOS.items(): guarda(f, h())
    if "--mapas" in sys.argv:
        for f, h in LARGOS.items(): guarda(f, h())
    for c in TALLER:
        for k, v in taller(c).items(): print(c, k, v["visto"]["pasos"], v["visto"].get("error"), repr(v["visto"]["dicho"][:170]))
