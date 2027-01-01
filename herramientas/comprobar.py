#!/usr/bin/env python3
"""Comprueba el libro antes de publicarlo. Si encuentra algo mal, lo escribe y termina con un 1, y el flujo se para ahí.

    python3 herramientas/comprobar.py

Mira que cada capítulo del índice exista, que cada visualizador y cada archivo de datos que cita un capítulo estén en su sitio,
que los enlaces entre capítulos lleven a algún sitio, y que lo que afirman los capítulos sea lo que sale al ejecutar los programas.
"""
import json, pathlib, re, sys
RAIZ = pathlib.Path(__file__).resolve().parent.parent; mal, n = [], dict(capitulos=0, visualizadores=0, datos=0, enlaces=0)
indice = re.findall(r"- file: (\S+)", (RAIZ / "myst.yml").read_text("utf-8")); rutas = {re.sub(r"^\d+-", "", pathlib.Path(f).stem) for f in indice}
for f in indice:
    p = RAIZ / f; n["capitulos"] += 1
    if not p.exists(): mal.append(f"myst.yml cita {f}, que no existe"); continue
    t = p.read_text("utf-8"); dice = lambda q: mal.append(f"{f}: {q}")
    for w, cfg in re.findall(r"^```\{anywidget\} (\S+)\n(.*?)\n```", t, re.S | re.M):
        n["visualizadores"] += 1
        if not (p.parent / w).exists(): dice(f"falta el visualizador {w}")
        try: C = json.loads(cfg)
        except ValueError as e: dice(f"la configuración de {w} no se entiende ({e})"); continue
        for v in C.get("variantes") or [C]:
            a = v.get("archivo") or C.get("archivo")
            if not a: continue
            n["datos"] += 1
            if not (RAIZ / a).exists(): dice(f"faltan los datos {a}")
    for a in re.findall(r"^```\{literalinclude\} (\S+)", t, re.M):
        if not (p.parent / a).exists(): dice(f"falta {a}")
    prosa = re.sub(r"`[^`\n]*`", "", re.sub(r"^```.*?^```", "", t, flags=re.S | re.M))  # lo que está escrito como código no es un enlace
    for a in re.findall(r"\]\(([^)\s:#]+\.md)", prosa):
        n["enlaces"] += 1
        if not (p.parent / a).exists(): dice(f"enlaza a {a}, que no existe")
for a in sorted((RAIZ / "datos").rglob("*.json")):
    try: json.loads(a.read_text("utf-8"))
    except ValueError: mal.append(f"{a.relative_to(RAIZ)} no es un JSON válido")
def vale(q, si):
    n["afirmaciones"] = n.get("afirmaciones", 0) + 1
    if not si: mal.append(q)
conf = lambda t, w: [json.loads(x) for x in re.findall(r"^```\{anywidget\} \S*/" + w + r"\.mjs\n(.*?)\n```", t, re.S | re.M)]

sys.path.insert(0, str(RAIZ / "herramientas")); import datos as H      # las mismas funciones que calculan los datos
lee = lambda f: (RAIZ / f).read_text("utf-8"); js = lambda f: json.loads(lee(f)); miles = lambda k: f"{k:,}".replace(",", "\u202f") if k > 9999 else str(k)
# Capítulo 14: ser goloso
T = lee("capitulos/14-goloso.md"); G, B = H.goloso, lambda k, ms: H.cuantas(k, ms)[k]; W = {w: conf(T, w) for w in ("cambio", "paso", "fiar", "aula", "adivina", "taller")}; S = [1, 2, 5, 10]; R = [1, 3, 4]; GB = [1, 3, 6, 12, 24, 30]
E, raro = H.experimento(); A = js("datos/14/aula.json"); M = js("datos/14/monedas.json"); fila = lambda X: {r: len(v) for r, v in X["reglas"].items()}; PR = {k: lee(f"programas/14/{k}.py") for k in ("cambio", "mejor", "fiar", "aula")}
vale("capítulo 14: los datos son los que salen hoy", A["experimento"] == E and A["raro"] == json.loads(json.dumps(H.ficha(f"Día {E['raro'][0]}", raro))) and A["dias"] == json.loads(json.dumps([H.ficha(k, v) for k, v in H.DIAS.items()])) and js("datos/14/taller.json") == H.taller() and js("datos/14/pasos.json") == {"8": H.cambio_pasos(8, [10, 5, 2, 1])})
vale("capítulo 14: los programas del texto son los que se ejecutan", all(x in PR[k] and x in T for k, x in (("cambio", PR["cambio"].split("\n\nprint")[0]), ("mejor", PR["mejor"].split("\n\n", 1)[1].split("\n\nprint")[0]), ("aula", PR["aula"].split("\n\n", 1)[1].split("\n\nprint")[0]))) and "siete líneas" in T and len(PR["cambio"].split("\n\nprint")[0].split("\n")) == 7)
vale("capítulo 14: devolver 8", G(8, S) == [5, 2, 1] and B(18, S) == 4 and all(len(G(k, S)) == B(k, S) for k in W["cambio"][0]["cantidades"]) and sorted(W["cambio"][0]["monedas"]) == S)
vale("capítulo 14: son 20 pasos", len(js("datos/14/pasos.json")["8"]["pasos"]) == 20 == H.pasos_de("cambio", 8, S) and "Son 20 pasos" in T)
vale("capítulo 14: el 1, el 3 y el 4", G(6, R) == [4, 1, 1] and B(6, R) == 2 and sorted(W["cambio"][1]["monedas"]) == R and all(len(G(k, R)) > B(k, R) for k in W["cambio"][1]["cantidades"]))
vale("capítulo 14: los 48 peniques", G(48, GB) == [30, 12, 6] and B(48, GB) == 2 and "30 + 12 + 6" in T)
vale("capítulo 14: hasta dónde probar", H.limite(S) == 15 and H.limite(H.SISTEMAS["euros"]) == 300 and not H.fallos(S, 3000) and not H.fallos(H.SISTEMAS["euros"], 3000) and "probar hasta 14" in T and "hasta 2,99 €" in T)
vale("capítulo 14: la de 12 lo estropea", G(15, [*S, 12]) == [12, 2, 1] and G(15, S) == [10, 5] and H.fallos([*S, 12], 15) == [15])
P = [(1, a, b) for a in range(2, 13) for b in range(a + 1, 13)]; F = [p for p in P if H.fallos(p, H.limite(p) - 1)]
vale("capítulo 14: 55 maneras, y falla en 28", (len(P), len(F)) == (55, 28) and "Hay 55 maneras. En 28" in T and all(bool(H.fallos(p, 300)) == (p in F) for p in P))
vale("capítulo 14: las monedas del visualizador", [sorted(s["monedas"]) for s in W["fiar"][0]["sistemas"]] == [S, R, H.SISTEMAS["euros"], GB])
C = {k: (H.pasos_de("cambio", k, S), H.pasos_mejor(k, S)) for k in (10, 20, 30, 40)}
vale("capítulo 14: la tabla de los pasos", all(re.search(rf"^\| {k} \| {a} pasos \| (\*\*)?{miles(b)} pasos(\*\*)? \|$", T, re.M) for k, (a, b) in C.items()) and M["pasos"] == {str(k): dict(goloso=a, todo=b) for k, (a, b) in C.items()} and all(H.pasos_de("mejor", k, ms) == H.pasos_mejor(k, ms) for k, ms in ((6, R), (13, R), (10, S), (14, S))) and "da 40 en 23 pasos" in T)
vale("capítulo 14: tres cuartos de hora", 44 < C[40][1] / 1e7 / 60 < 46 and B(40, S) == len(G(40, S)) == 4)
L, MA, MI = A["dias"]; vale("capítulo 14: los tres días", [d["mejor"] for d in A["dias"]] == [4, 4, 4] and [fila(d) for d in A["dias"]] == [dict(empieza=2, corta=4, choca=4, acaba=4), dict(empieza=4, corta=3, choca=4, acaba=4), dict(empieza=3, corta=2, choca=4, acaba=4)])
horas = lambda X, r: [X["clases"][i] for i in X["reglas"][r]]; a, z = horas(L, "empieza")[0]
vale("capítulo 14: por qué caen", z - a == 10 and sum(H.choca((a, z), c) for c in L["clases"]) - 1 == 3 and [y - x for x, y in horas(MA, "corta")[:2]] == [2, 2] and sum(any(H.choca(c, d) for d in horas(MA, "corta")[:2]) for c in MA["clases"]) - 2 == 3)
Q = W["adivina"][0]; vale("capítulo 14: los diez mil días", [b["n"] for b in Q["barras"]] == [E["bien"][r] for r in H.REGLAS] and all(b["texto"].replace("\u202f", "") == str(b["n"]) for b in Q["barras"]) and E["raro"] == [5695] and Q["opciones"][Q["acierto"]] == "La que antes acaba" and E["clases"] == 10 and "el 5695" in T)
X = A["raro"]; f, e, g = (X["clases"]["ABCDEFGHIJ".index(c)] for c in "FEG"); vale("capítulo 14: el día 5695", X["mejor"] == 4 and fila(X)["choca"] == 3 and X["reglas"]["choca"][0] == 5 and [c for c in X["clases"] if c != f and H.choca(c, f)] == [e, g] and {4, 6} <= set(X["reglas"]["acaba"]))
vale("capítulo 14: cambiar la regla en el taller", "return clase[2]" in PR["aula"] and (lambda q: (exec(PR["aula"].replace("clase[2]", "clase[1]").replace("print(elegidas)", ""), q), q["elegidas"])[1])({}) == ["A", "E"])
vale("capítulo 14: el cajero", (lambda q: (exec(PR["cambio"].split("\n\nprint")[0], q), q["cambio"](60, [50, 20]), q["cambio"](8, S))[1:])({}) == ([50], [1] * 8) and G(60, [20, 50]) is None and B(60, [20, 50]) == 3)
vale("capítulo 14: soluciones 1 a 4", G(10, R) == [4, 4, 1, 1] and B(10, R) == 3 and H.fallos([1, 7, 10], 16)[0] == 14 and B(14, [1, 7, 10]) == 2 and [k for k in (80, 90, 100, 110) if G(k, [20, 50])] == [90, 100] and B(80, [20, 50]) == B(110, [20, 50]) == 4)
K = [(9, 12), (11, 13), (12, 14), (13, 16), (15, 17)]; vale("capítulo 14: solución 5", H.elige(K, "acaba") == [K[0], K[2], K[4]] and H.la_mejor(K) == 3 and H.elige(K, "corta") == [K[1], K[4]])
def tarde(c): return [(-b, -a) for a, b in c]
az = H.random.Random(7); D = [H.dia(az) for _ in range(3000)]; vale("capítulo 14: soluciones 6 y 7", 6 + 5 > 10 == 5 + 5 and 30 < 20 + 20 and all(len(H.elige(tarde(d), "acaba")) == H.la_mejor(d) for d in D))
chico = lambda m: max(k for k in range(1, 200) if B(k, S) == (B(k, [x for x in S if x < m]) or 0)); vale("capítulo 14: solución 8", (chico(10), chico(5), chico(2)) == (9, 4, 1))

print("\n".join(mal) if mal else "Todo bien: " + ", ".join(f"{v} {k}" for k, v in n.items())); sys.exit(bool(mal))
