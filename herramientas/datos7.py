#!/usr/bin/env python3
"""Los datos de la parte VII (capítulos 28 a 30): el horario, el corrector y el metro.
Como en datos.py, todo sale de ejecutar los programas.

    python3 herramientas/datos7.py
    python3 herramientas/datos7.py --reglas     repite también lo que tarda: los horarios perfectos con cada grupo de reglas
"""
import bisect, collections, heapq, itertools, json, pathlib, re, subprocess, sys
from datos import guarda, lee
from datos5 import cod, corre, programa
from datos6 import suerte
RAIZ = pathlib.Path(__file__).resolve().parent.parent
def nodo(t, *datos):
    """Ejecuta JavaScript que puede usar los visualizadores (en W) y devuelve lo que conteste."""
    c = "const W = {}; for (const n of ['horario','corrector','metro','atajo']) W[n] = await import('./widgets/' + n + '.mjs'); const D = " + json.dumps(datos) + "; console.log(JSON.stringify((() => { " + t + " })()));"
    return json.loads(subprocess.run(["node", "--input-type=module", "-"], input=c, cwd=RAIZ, capture_output=True, text=True, check=True).stdout)

# --- Capítulo 28: el horario
GRUPOS, MATERIAS, DIAS, HORAS = ["1.º", "2.º", "3.º", "4.º", "5.º"], ["Mates", "Física", "Lengua", "Inglés"], ["lunes", "martes", "miércoles"], [16, 17, 18, 19]
NUNCA = {"Mates": ["miércoles"], "Física": ["martes"], "Lengua": [18, 19], "Inglés": ["lunes"]}
ACADEMIA = dict(grupos=GRUPOS, materias=MATERIAS, dias=DIAS, horas=HORAS, aulas=2, nunca=NUNCA)
CLASES, RATOS = [(g, m) for g in GRUPOS for m in MATERIAS], [(d, h) for d in DIAS for h in HORAS]
def por_lista(porgrupos=True):
    """Volver atrás, cogiendo las clases en el orden de la lista. Cuántas veces pone una."""
    orden = [(g, m) for g in range(5) for m in range(4)] if porgrupos else [(g, m) for m in range(4) for g in range(5)]
    no = [[int(d in NUNCA[m] or h in NUNCA[m]) for d, h in RATOS] for m in MATERIAS]
    return nodo("""const [L, no] = D, n = [], g = L.map(() => 0), G = [0,0,0,0,0].map(() => 0), M = [0,0,0,0], A = Array(12).fill(0); let k = 0;
const s = i => { if (i === 20) return true; const [a, b] = L[i]; for (let t = 0; t < 12; t++) { if (no[b][t] || A[t] > 1 || G[a] >> t & 1 || M[b] >> t & 1) continue; k++; A[t]++; G[a] ^= 1 << t; M[b] ^= 1 << t; const r = s(i + 1); A[t]--; G[a] ^= 1 << t; M[b] ^= 1 << t; if (r) return true; } return false; }; return s(0) ? k : null;""", orden, no)
REGLAS = ["sola", "mates", "cierra", "tres"]
VACIAS = [sum(1 for x in range(4) if not m >> x & 1 and m >> x + 1 and m & (1 << x) - 1) for m in range(16)]      # huecos de una tarde, según qué horas tiene
def perfecto(reglas, tope=40):
    """El horario con menos huecos que cumple las reglas, o None si no hay ninguno.
    Mira todas las maneras de poner las cuatro clases de un grupo, y junta cinco. Los grupos son iguales entre sí, así que basta con cogerlas en orden."""
    no = [{t for t, (d, h) in enumerate(RATOS) if d in NUNCA[m] or h in NUNCA[m]} for m in MATERIAS]; F = []
    for t in itertools.product(range(12), repeat=4):
        if len(set(t)) < 4 or any(t[m] in no[m] for m in range(4)) or ("mates" in reglas and t[0] % 4 == 3) or ("cierra" in reglas and 11 in t): continue
        D = [sum(1 << x % 4 for x in t if x // 4 == d) for d in range(3)]
        if "sola" in reglas and any(m.bit_count() == 1 for m in D): continue
        F.append((sum(VACIAS[m] for m in D), t, sum(1 << x for x in t)))
    F.sort(); profes = lambda U: sum(VACIAS[u >> 4 * d & 15] for u in U for d in range(3))
    def sigue(k, desde, U, una, dos, g, K):
        for i in range(desde, len(F)):
            h, t, b = F[i]
            if g + h * (5 - k) > K: break      # están por orden de huecos: los que quedan tienen los mismos o más
            if b & dos or any(u >> x & 1 for u, x in zip(U, t)): continue
            V = [u | 1 << x for u, x in zip(U, t)]
            if "tres" in reglas and any(v >> 4 * d & 15 == 15 for v in V for d in range(3)): continue
            if k == 4:
                if g + h + profes(V) <= K: return [i]
            elif (s := sigue(k + 1, i + 1, V, una | b, dos | una & b, g + h, K)): return [i] + s
    if not sigue(0, 0, [0] * 4, 0, 0, 0, 10 ** 6): return None
    K = next(K for K in range(tope) if sigue(0, 0, [0] * 4, 0, 0, 0, K)); return dict(huecos=K, puesto=[x for i in sigue(0, 0, [0] * 4, 0, 0, 0, K) for x in F[i][1]])
def reglas():
    """Los dieciséis grupos de reglas. Sin ninguna, el horario es el que sale de quitar huecos."""
    S = {" ".join(q): perfecto(q) for k in range(5) for q in itertools.combinations(REGLAS, k)}; h = corre("28/mejora")[0]["horario"]; S[""] = dict(huecos=0, puesto=[RATOS.index(h[c]) for c in CLASES]); return dict(sale=S)

# --- Capítulo 29: el corrector
PALABRAS = re.findall(r"[a-záéíóúüñ]+", lee("textos/quijote.txt").lower()); VECES = collections.Counter(PALABRAS)
def palabras():
    """Las palabras del Quijote, juntando las que salen las mismas veces."""
    G = collections.defaultdict(list)
    for p in sorted(VECES): G[VECES[p]].append(p)
    return dict(total=len(PALABRAS), veces={str(k): " ".join(G[k]) for k in sorted(G)})
LETRAS = "abcdefghijklmnñopqrstuvwxyzáéíóúü"
def a_un_cambio(p):
    s = set()
    for i in range(len(p) + 1):
        a, l = p[:i], p[i:]; s |= {a + l[1:], a + l[1:2] + l[:1] + l[2:]} | {a + x + l for x in LETRAS} | {a + x + l[1:] for x in LETRAS}
    return s - {p}
cerca = lambda p: sorted((x for x in a_un_cambio(p) if x in VECES), key=lambda x: (-VECES[x], x))
LARGAS = [p for p in sorted(VECES) if len(p) > 3]; HASTA = list(itertools.accumulate(VECES[p] for p in LARGAS))
def errata(az):
    """Una palabra del libro, de cuatro letras o más, y la misma con un despiste."""
    while True:
        p = LARGAS[bisect.bisect_right(HASTA, next(az) % HASTA[-1])]; k, i, x = next(az) % 4, next(az) % len(p), LETRAS[next(az) % 27]
        e = [p[:i] + p[i + 1:], p[:i] + x + p[i + 1:], p[:i] + x + p[i:], p[:i] + p[i + 1:i + 2] + p[i] + p[i + 2:]][k]
        if e != p: return p, e
def examen(veces=10000, semilla=29):
    az = suerte(semilla); R = collections.Counter()
    for _ in range(veces):
        p, e = errata(az)
        if e in VECES: R["no se ven"] += 1; continue
        c = cerca(e); R["bien"] += c[0] == p; R["entre tres"] += p in c[:3]; R["a suertes"] += 1 / len(c); R["solo una"] += len(c) == 1
    return R

# --- Capítulo 30: el metro
LINEAS = {"1": ["Playa", 1, "Mercado", 3, "Plaza", 1, "Teatro", 5, "Hospital"], "2": ["Norte", 3, "Museo", 3, "Plaza", 4, "Río", 1, "Puerto"], "3": ["Faro", 2, "Mercado", 1, "Museo", 3, "Jardín", 2, "Campus"], "4": ["Feria", 4, "Río", 5, "Teatro", 2, "Campus", 2, "Estadio"]}
SITIOS = {"Playa": [6, 50, "b"], "Mercado": [27, 50, "e"], "Plaza": [50, 50, "c"], "Teatro": [71, 50, "f"], "Hospital": [93, 50, "a"], "Norte": [50, 5, "i"], "Museo": [50, 27, "i"], "Río": [50, 74, "d"], "Puerto": [50, 95, "d"], "Faro": [7, 72, "b"], "Jardín": [66, 14, "a"], "Campus": [79, 30, "d"], "Feria": [27, 92, "b"], "Estadio": [86, 9, "a"]}
METRO = dict(sitios=SITIOS, lineas=LINEAS, cambio=4, de="Faro", a="Feria"); ESTACIONES = list(SITIOS)
TRAMOS = [(l, L[i], L[i + 2], L[i + 1]) for l, L in LINEAS.items() for i in range(0, len(L) - 2, 2)]
def rutas(de, a, que, sin=()):
    """La mejor ruta en paradas, en minutos o en transbordos. Un punto es una estación y una línea. Devuelve (paradas, transbordos, minutos, camino)."""
    M = collections.defaultdict(list)
    for l, x, y, m in TRAMOS:
        if x not in sin and y not in sin: M[x, l].append(((y, l), m)); M[y, l].append(((x, l), m))
    for e in ESTACIONES:
        for l, k in itertools.permutations([l for l in LINEAS if e in LINEAS[l]], 2): M[e, l].append(((e, k), METRO["cambio"]))
    q, V = [((0, 0), (0, 0, 0), ((de, l),)) for l in LINEAS if de in LINEAS[l]], set(); heapq.heapify(q)
    while q:
        c, (p, t, m), cam = heapq.heappop(q); x = cam[-1]
        if x in V: continue
        V.add(x)
        if x[0] == a: return p, t, m, cam
        for y, k in M[x]:
            if y not in V: s = y[0] != x[0]; n = (p + s, t + (not s), m + k); heapq.heappush(q, ({"paradas": (n[0], n[2]), "minutos": (n[2], n[1]), "cambios": (n[1], n[2])}[que], n, cam + (y,)))
def trozos(sin):
    """En cuántos trozos queda el metro si cierra una estación."""
    V = {e: set() for e in ESTACIONES if e != sin}; F, R = set(V), []
    for _, x, y, _ in TRAMOS:
        if sin not in (x, y): V[x].add(y); V[y].add(x)
    while F:
        q = [F.pop()]; t = list(q)
        while q:
            for y in V[q.pop()] & F: F.discard(y); q.append(y); t.append(y)
        R.append(sorted(t))
    return sorted(R, key=len)
def reparto(coches, atajo):
    """Cada conductor cambia de camino mientras encuentre otro más rápido, de diez en diez. Coches por arriba, por abajo y por el atajo, y lo que tarda cada camino."""
    n = [0, 0, 0]
    def tarda(n): a, b = (n[0] + n[2]) / 100, (n[1] + n[2]) / 100; return [a + 45, 45 + b, a + b]
    for k in range(coches // 10):
        t = tarda(n); i = min(range(3 if atajo else 2), key=lambda i: t[i]); n[i] += 10
    while True:
        t = tarda(n); i = max((i for i in range(3) if n[i]), key=lambda i: t[i]); C = []
        for j in range(3 if atajo else 2):
            if j != i: m = list(n); m[i] -= 10; m[j] += 10; C.append((tarda(m)[j], j, m))
        b = min(C)
        if b[0] >= t[i] - 1e-9: return n, tarda(n)
        n = b[2]

TALLER = {"28": {"horario": "El horario", "mejora": "Con menos huecos"}, "29": {"corrector": "El corrector"}, "30": {"torpe": "Un punto por estación", "metro": "Un punto por andén"}}
def taller(cap):
    e = {}; exec(lee("widgets/taller.mjs").split("String.raw`")[1].split("`;")[0], e)
    return {k: dict(nombre=v, codigo=cod(f"{cap}/{k}"), visto=e["ejecuta"](cod(f"{cap}/{k}"))) for k, v in TALLER[cap].items()}
DATOS = {**{f"datos/{c}/taller.json": (lambda c=c: taller(c)) for c in TALLER}, "datos/29/palabras.json": palabras}
LARGOS = {"datos/28/reglas.json": reglas}      # comprobar.py solo repite una parte: todos tardan un par de minutos

if __name__ == "__main__":
    for f, h in DATOS.items(): guarda(f, h())
    if "--reglas" in sys.argv:
        for f, h in LARGOS.items(): guarda(f, h())
    for c in TALLER:
        for k, v in taller(c).items(): print(c, k, v["visto"]["pasos"], v["visto"].get("error"), repr(v["visto"]["dicho"][:170]))
