#!/usr/bin/env python3
"""Los datos de la parte V (capítulos 20 a 24): los mapas, las olas, ir hasta el fondo, el camino más corto y el cable.
Como en datos.py, todo sale de ejecutar los programas.

    python3 herramientas/datos5.py
"""
import contextlib, functools, heapq, io, itertools, random, re
from collections import deque
from datos import guarda, lee
import datos1
from datos4 import N, compara
cod = lambda f: lee(f"programas/{f}.py").rstrip("\n")
def parte(f):
    """Las funciones del programa, sin las líneas de después, las que lo ponen en marcha."""
    return "\n\n".join(b for b in re.split(r"\n\n(?=\S)", cod(f)) if re.match(r"import|from|def", b))
def programa(f): e = {}; exec(compile(parte(f), "<libro>", "exec"), e); return e
pasos = lambda f, funcion, *datos: datos1.pasos(f, funcion, *datos, cambia=lambda _: parte(f))
def corre(f, *cambios):
    """Ejecuta el programa entero, con algún cambio si se pide, y devuelve lo que queda guardado y lo que escribe."""
    t = cod(f)
    for a, b in cambios: assert a in t, a; t = t.replace(a, b)
    e, s = {}, io.StringIO()
    with contextlib.redirect_stdout(s): exec(compile(t, "<libro>", "exec"), e)
    return e, s.getvalue()

# --- Capítulo 20: dibujar el problema
def trazos(lineas, desde):
    """De cuántas maneras se dibujan todas las líneas de un trazo, empezando en un punto."""
    def sigue(p, quedan): return 1 if not quedan else sum(sigue(l[1] if l[0] == p else l[0], quedan - {i}) for i, l in enumerate(lineas) if i in quedan and p in l)
    return sigue(desde, frozenset(range(len(lineas))))
def rio():
    """Las situaciones permitidas, los viajes que hacen falta para cada una y las líneas que las unen."""
    f = programa("21/rio")["cruces"]; D, L, q = {(0, 0, 0, 0): 0}, set(), deque([(0, 0, 0, 0)])
    while q:
        s = q.popleft()
        for v in f(s):
            L.add(frozenset((s, v)))
            if v not in D: D[v] = D[s] + 1; q.append(v)
    return D, L

# --- Capítulo 21: ola a ola. Y el 22: hasta el fondo
def olas(vecinos, inicio):
    """Lo mismo que «ola.py», para mapas que no están escritos: «vecinos» dice a dónde se puede ir."""
    D, q = {inicio: 0}, deque([inicio])
    while q:
        x = q.popleft()
        for y in vecinos(x):
            if y not in D: D[y] = D[x] + 1; q.append(y)
    return D
def cuadricula(n):
    """Las esquinas de una cuadrícula de n por n manzanas, como el diccionario de «ola.py»."""
    return {(f, c): [(f + a, c + b) for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)) if 0 <= f + a <= n and 0 <= c + b <= n] for f in range(n + 1) for c in range(n + 1)}
@functools.lru_cache(None)
def caminos(n):
    """Cuántos caminos hay de una punta a la otra sin pasar dos veces por la misma esquina."""
    M = cuadricula(n); fin = (n, n); V = set()
    def sigue(x):
        if x == fin: return 1
        V.add(x); r = sum(sigue(y) for y in M[x] if y not in V); V.discard(x); return r
    return sigue((0, 0))
def rutas(M, a, b, v=()):
    if a == b: yield v + (a,); return
    for c in M[a]:
        if c not in v: yield from rutas(M, c, b, v + (a,))
def lados(M, f, c): return [(f + a, c + b) for a, b in ((0, 1), (1, 0), (0, -1), (-1, 0)) if 0 <= f + a < len(M) and 0 <= c + b < len(M[0]) and M[f + a][c + b] != "#"]
def punta(M, x): return next((f, F.index(x)) for f, F in enumerate(M) if x in F)
def por_olas(M): D = olas(lambda p: lados(M, *p), punta(M, "A")); b = D[punta(M, "B")]; return dict(largo=b, miradas=sum(d <= b for d in D.values()), todas=len(D))
def al_fondo(M):
    """Derecha, abajo, izquierda, arriba: siempre adelante, y un paso atrás si no hay salida."""
    B, pila, atras = punta(M, "B"), [punta(M, "A")], 0; V = {pila[0]}
    while pila[-1] != B:
        y = next((y for y in lados(M, *pila[-1]) if y not in V), None)
        if y: V.add(y); pila.append(y)
        else: pila.pop(); atras += 1
    return dict(largo=len(pila) - 1, miradas=len(V), atras=atras)
def jarras(a, b):
    """De una situación de las dos jarras, a cuáles se puede pasar: llenar, vaciar o echar de una a la otra."""
    return lambda s: {(a, s[1]), (s[0], b), (0, s[1]), (s[0], 0), (s[0] - min(s[0], b - s[1]), s[1] + min(s[0], b - s[1])), (s[0] + min(s[1], a - s[0]), s[1] - min(s[1], a - s[0]))} - {s}
caballo = lambda s: [(s[0] + a, s[1] + b) for a, b in itertools.product((-2, -1, 1, 2), repeat=2) if abs(a) != abs(b) and 0 <= s[0] + a < 8 and 0 <= s[1] + b < 8]

# --- Capítulo 23: el camino más corto
def con_brujula(M, guia=True):
    """El montón, sumando a lo andado lo que faltaría sin muros. Devuelve el largo y cuántas casillas salen del montón."""
    A, B = punta(M, "A"), punta(M, "B"); falta = lambda p: abs(p[0] - B[0]) + abs(p[1] - B[1]); H, V, n = [(falta(A) * guia, falta(A), A, 0)], set(), 0
    while H:
        _, _, p, g = heapq.heappop(H)
        if p in V: continue
        V.add(p); n += 1
        if p == B: return dict(largo=g, miradas=n)
        for y in lados(M, *p):
            if y not in V: heapq.heappush(H, ((g + 1 + falta(y) * guia), falta(y), y, g + 1))
def carreteras(n, s=23):
    """Un mapa al azar: n sitios en fila, unidos cada uno con el siguiente, y otras n carreteras entre dos cualesquiera."""
    az, M = random.Random(s), {i: [] for i in range(n)}
    for a, b in [(i, i + 1) for i in range(n - 1)] + [tuple(az.sample(range(n), 2)) for _ in range(n)]: k = az.randint(1, 99); M[a].append((b, k)); M[b].append((a, k))
    return M
class C(tuple):
    """Una pareja (minutos, sitio) que apunta cuántas veces se compara."""
    veces = 0
    def __lt__(s, o): C.veces += 1; return tuple.__lt__(s, o)
def con_monton(M, a=0):
    """Lo de «corto.py», contando las comparaciones que hace el montón."""
    C.veces = 0; mejor, P = {}, [C((0, a))]
    while P:
        m, x = heapq.heappop(P)
        if x not in mejor:
            mejor[x] = m
            for y, k in M[x]: heapq.heappush(P, C((m + k, y)))
    return mejor, C.veces
def mirando(M, a=0):
    """Lo mismo sin montón: cada vez se miran todos los pendientes para encontrar el más cercano."""
    mejor, P, veces = {}, {a: 0}, 0
    while P:
        veces += len(P); x = min(P, key=lambda p: (P[p], p)); m = P.pop(x); mejor[x] = m
        for y, k in M[x]:
            if y not in mejor and m + k < P.get(y, 1e9): P[y] = m + k
    return mejor, veces

# --- Capítulo 24: unirlo todo por menos
def grupos(pueblos, tramos):
    J = {p: p for p in pueblos}
    def g(p):
        while J[p] != p: p = J[p]
        return p
    for _, a, b in tramos: J[g(a)] = g(b)
    return len({g(p) for p in pueblos})
def maneras(pueblos, tramos):
    """Todas las maneras de unir los pueblos sin que sobre ningún tramo, con sus kilómetros."""
    return [(sum(t[0] for t in T), T) for T in itertools.combinations(tramos, len(pueblos) - 1) if grupos(pueblos, T) == 1]

TALLER = {"20": {"lineas": "Contar líneas", "vecinos": "Las calles"}, "21": {"ola": "Ola a ola", "rio": "El río"}, "22": {"trozos": "Cuántos trozos", "orden": "La tortilla", "papeleo": "El papeleo"}, "23": {"corto": "El camino más corto", "bateria": "La batería"}, "24": {"cable": "El cable"}}
def taller(cap):
    e = {}; exec(lee("widgets/taller.mjs").split("String.raw`")[1].split("`;")[0], e)
    return {k: dict(nombre=v, codigo=cod(f"{cap}/{k}"), visto=e["ejecuta"](cod(f"{cap}/{k}"))) for k, v in TALLER[cap].items()}
DATOS = {f"datos/{c}/taller.json": (lambda c=c: taller(c)) for c in TALLER}

if __name__ == "__main__":
    for f, h in DATOS.items(): guarda(f, h())
    casa, puentes = (corre("20/lineas")[0][k] for k in ("casa", "puentes")); print("casa", {p: trazos(casa, p) for p in "ABCDE"}, "puentes", {p: trazos(puentes, p) for p in "ABCD"}, "río", len(rio()[0]), len(rio()[1]), rio()[0][1, 1, 1, 1])
    for n in range(1, 6): M = cuadricula(n); print("cuadrícula", n, len(M), caminos(n), pasos("21/ola", "ola", M, (0, 0)), programa("21/ola")["ola"](M, (0, 0))[n, n])
    print("grande", pasos("21/ola", "ola", cuadricula(99), (0, 0)), "jarras", min(d for s, d in olas(jarras(3, 5), (0, 0)).items() if 4 in s), len(olas(jarras(3, 5), (0, 0))), "caballo", olas(caballo, (0, 0))[7, 7], max(olas(caballo, (0, 0)).values()))
    for n in (100, 1000, 10000): M = carreteras(n); a, x = con_monton(M); b, y = mirando(M); assert a == b; print("carreteras", n, sum(map(len, M.values())) // 2, x, y, pasos("23/corto", "corto", M, 0) if n < 10000 else "")
    e = corre("24/cable")[0]; W = maneras(e["pueblos"], e["tramos"]); print("cable", len(W), min(W)[0], max(W)[0], sorted(w[0] for w in W)[:3], e["elegidos"])
    print({f"{c}/{k}": (v["visto"]["pasos"], v["visto"].get("error"), v["visto"]["dicho"][:160]) for c in TALLER for k, v in taller(c).items()})
