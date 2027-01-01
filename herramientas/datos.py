#!/usr/bin/env python3
"""Calcula los datos de los visualizadores. No hay nada escrito a mano: se ejecutan los programas y se apunta lo que pasa.

    python3 herramientas/datos.py
"""
import itertools, json, pathlib, random, sys
RAIZ = pathlib.Path(__file__).resolve().parent.parent
lee = lambda f: (RAIZ / f).read_text("utf-8")
def guarda(f, d): p = RAIZ / f; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", "utf-8")

# --- Un programa, línea a línea: qué línea se acaba de ejecutar y qué hay guardado después
def traza(codigo, funcion, *datos):
    """Ejecuta funcion(*datos) y devuelve [(línea, lo que hay guardado al acabarla)…] y lo que devuelve."""
    pasos, antes, espacio = [], [None], {}
    def mira(marco, que, _):
        if marco.f_code.co_filename != "<libro>" or marco.f_code.co_name != funcion: return None
        if que in ("line", "return") and antes[0]: pasos.append((antes[0], json.loads(json.dumps(dict(marco.f_locals)))))
        antes[0] = marco.f_lineno if que == "line" else None
        return mira
    exec(compile(codigo, "<libro>", "exec"), espacio); sys.settrace(mira)
    try: sale = espacio[funcion](*datos)
    finally: sys.settrace(None)
    return pasos, sale
def cambio_pasos(falta, monedas):
    """Los pasos del cambio goloso, con lo que se lee debajo. «cabe» es lo que se pregunta al predecir."""
    solo = lee("programas/14/cambio.py").split("\n\nprint")[0]; P, sale = traza(solo, "cambio", falta, monedas); L = solo.split("\n"); cada = []
    for n, v in P:
        t = L[n - 1].strip(); f, m = v["falta"], v.get("moneda"); p = dict(linea=n, falta=f, dado=v.get("dado", []))
        if t == "dado = []": p["nota"] = f"Hay que dar {falta}. La mano está vacía."
        elif t.startswith("for"):
            fin = cada and cada[-1]["linea"] == n + 1 and m == monedas[-1] and any(x["linea"] == n and x.get("moneda") == m for x in cada)
            p["nota"] = "No quedan monedas por mirar." if fin else f"{'Empieza por la más grande' if m == monedas[0] else 'Ahora, la siguiente'}: la de {m}."
        elif t.startswith("while"): p["cabe"] = m <= f; p["nota"] = (f"La de {m} cabe en {f}. La coge, sin pensar en nada más." if m <= f else f"La de {m} ya no cabe: no falta nada." if f == 0 else f"La de {m} no cabe en {f}.")
        elif t.startswith("dado.append"): p["nota"] = f"Pone una de {m}."
        elif t.startswith("falta ="): p["nota"] = f"Ahora {'falta' if f == 1 else 'faltan'} {f}." if f else "Ya no falta nada."
        elif t.startswith("return"): p["nota"] = f"Devuelve {v['dado']}. Son {len(v['dado'])} monedas."
        if m is not None: p["moneda"] = m
        cada.append(p)
    return dict(codigo=L, total=falta, monedas=monedas, pasos=cada, sale=sale)

# --- Monedas
def goloso(n, ms):
    c = []
    for m in sorted(ms, reverse=True):
        while n >= m: c.append(m); n -= m
    return c if n == 0 else None
def cuantas(hasta, ms):
    """Con cuántas monedas, como poco, se hace cada cantidad (None si no se puede)."""
    b = [0] + [None] * hasta
    for x in range(1, hasta + 1):
        o = [b[x - m] for m in ms if m <= x and b[x - m] is not None]
        if o: b[x] = 1 + min(o)
    return b
def fallos(ms, hasta): b = cuantas(hasta, ms); return [x for x in range(1, hasta + 1) if b[x] is not None and (goloso(x, ms) is None or len(goloso(x, ms)) > b[x])]
limite = lambda ms: sum(sorted(ms)[-2:])      # si falla alguna vez, falla antes de aquí (Kozen y Zaks, 1994)
def pasos_de(funcion, n, ms):
    """Los pasos (líneas ejecutadas) de una llamada a «cambio» o a «mejor», ejecutándola de verdad."""
    f, k, esp = {"cambio": "cambio", "mejor": "mejor"}[funcion], [0], {}; cod = lee(f"programas/14/{f}.py").split("\n\nprint")[0]; exec(compile(cod, "<libro>", "exec"), esp); esp["monedas"] = sorted(ms, reverse=True)
    def mira(marco, que, _):
        if marco.f_code.co_filename != "<libro>": return None
        if que == "line": k[0] += 1
        return mira
    sys.settrace(mira)
    try: esp[funcion](*((n, esp["monedas"]) if funcion == "cambio" else (n,)))
    finally: sys.settrace(None)
    return k[0]
def pasos_mejor(n, ms):
    """Lo mismo para «mejor», con una cuenta: así se sabe cuántos pasos daría sin esperar a que acabe. En cada llamada hay un if, y luego o un
    return, o la lista vacía, el for (una vez por moneda y otra para acabar), un if por moneda, un append por cada una que cabe y el return."""
    L = [2]
    for x in range(1, n + 1): caben = [m for m in ms if m <= x]; L.append(4 + 2 * len(ms) + len(caben) + sum(L[x - m] for m in caben))
    return L[n]
SISTEMAS = {"siempre": [1, 2, 5, 10], "euros": [1, 2, 5, 10, 20, 50, 100, 200], "134": [1, 3, 4], "libras": [1, 3, 6, 12, 24, 30]}

# --- Un aula y muchas clases. Las horas, en medias horas: 18 son las 9:00
choca = lambda a, b: a[0] < b[1] and b[0] < a[1]
REGLAS = {"empieza": lambda c, q: c[0], "corta": lambda c, q: c[1] - c[0], "choca": lambda c, q: sum(choca(c, d) for d in q) - 1, "acaba": lambda c, q: c[1]}
def elige(clases, regla):
    """Coge la mejor según la regla (si empatan, la que antes empieza), tacha las que chocan con ella, y otra vez."""
    quedan, van = list(clases), []
    while quedan: x = min(quedan, key=lambda c: (REGLAS[regla](c, quedan), c)); van.append(x); quedan = [c for c in quedan if not choca(c, x)]
    return van
def la_mejor(clases):
    """Cuántas caben como mucho, probando todos los grupos posibles."""
    for k in range(len(clases), 0, -1):
        if any(all(a[1] <= b[0] for a, b in zip(s, s[1:])) for s in itertools.combinations(sorted(clases), k)): return k
    return 0
def dia(azar, n=10):
    s = set()
    while len(s) < n: a = azar.randrange(18, 41); s.add((a, min(42, a + azar.randint(1, 8))))
    return sorted(s)
DIAS = {"Lunes": [(18, 28), (19, 22), (22, 25), (25, 28), (28, 32)], "Martes": [(18, 22), (21, 23), (22, 26), (25, 27), (26, 31), (32, 36)],
        "Miércoles": [(18, 25), (19, 22), (21, 23), (22, 26), (26, 30), (29, 31), (30, 34)]}
def ficha(nombre, clases): return dict(nombre=nombre, clases=clases, mejor=la_mejor(clases), reglas={r: [clases.index(c) for c in elige(clases, r)] for r in REGLAS})
def experimento(dias=10000, semilla=2027):
    azar, bien, raro = random.Random(semilla), dict.fromkeys(REGLAS, 0), []
    for t in range(1, dias + 1):
        d = dia(azar); m = la_mejor(d)
        for r in REGLAS:
            if len(elige(d, r)) == m: bien[r] += 1
            elif r == "choca": raro.append((t, d))
    return dict(dias=dias, clases=10, semilla=semilla, bien=bien, raro=[t for t, _ in raro]), raro[0][1]

def taller():
    """Los programas que se pueden tocar, con lo que sale al ejecutarlos (el mismo Python que corre en la página)."""
    espacio = {}; exec(lee("widgets/taller.mjs").split("String.raw`")[1].split("`;")[0], espacio)
    N = {"cambio": "El goloso", "mejor": "Probarlo todo", "fiar": "¿Me puedo fiar?", "aula": "Un aula"}
    return {k: dict(nombre=v, codigo=lee(f"programas/14/{k}.py").rstrip("\n"), visto=espacio["ejecuta"](lee(f"programas/14/{k}.py").rstrip("\n"))) for k, v in N.items()}

if __name__ == "__main__":
    guarda("datos/14/pasos.json", {f"{n}": cambio_pasos(n, ms) for n, ms in ((8, [10, 5, 2, 1]),)})
    guarda("datos/14/taller.json", taller())
    E, raro = experimento()
    guarda("datos/14/aula.json", dict(dias=[ficha(k, v) for k, v in DIAS.items()], raro=ficha(f"Día {E['raro'][0]}", raro), experimento=E))
    print(E); print({k: (limite(v), fallos(v, limite(v) - 1)) for k, v in SISTEMAS.items()}); 
    C = {str(n): dict(goloso=pasos_de("cambio", n, SISTEMAS["siempre"]), todo=pasos_mejor(n, SISTEMAS["siempre"])) for n in (10, 20, 30, 40)}
    assert all(pasos_de("mejor", n, ms) == pasos_mejor(n, ms) for n, ms in ((1, [1, 3, 4]), (6, [1, 3, 4]), (17, [1, 3, 4]), (10, [1, 2, 5, 10]), (18, [1, 2, 5, 10])))
    guarda("datos/14/monedas.json", dict(sistemas=SISTEMAS, pasos=C)); print(C)
