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
def frases(q, *F):
    """Cada frase se construye con el número recién calculado, y tiene que estar tal cual en el capítulo."""
    for x in F: vale(f"{q}: el texto no dice «{x}»", x in T)
conf = lambda t, w: [json.loads(x) for x in re.findall(r"^```\{anywidget\} \S*/" + w + r"\.mjs\n(.*?)\n```", t, re.S | re.M)]

sys.path.insert(0, str(RAIZ / "herramientas")); import datos as H      # las mismas funciones que calculan los datos
lee = lambda f: (RAIZ / f).read_text("utf-8"); js = lambda f: json.loads(lee(f)); miles = lambda k: f"{k:,}".replace(",", "\u202f") if k > 9999 else str(k)
import datos1 as U
# Capítulo 1: el diploma
T = lee("capitulos/01-pregunta.md"); MJ = U.mejora(); AL = list(U.NOTAS); NT = U.NOTAS; quien = lambda f: max(NT, key=lambda k: f(NT[k])); W = {w: conf(T, w) for w in ("sobra", "disfraz")}
for f, h in U.DATOS.items(): vale(f"{f} es lo que sale hoy", js(f) == json.loads(json.dumps(h())))
vale("capítulo 1: cuatro maneras, cuatro ganadores", sorted(AL[r["gana"]] for r in MJ["reglas"]) == sorted(AL) and len(AL) == 4)
def corre(f, *cambios):
    c = lee(f"programas/{f}.py")
    for a, b in cambios: assert a in c, a; c = c.replace(a, b)
    import io, contextlib; s = io.StringIO()
    with contextlib.redirect_stdout(s): exec(compile(c, "<libro>", "exec"), {"__name__": "__main__"})
    return s.getvalue()
def falla(tipo, f, *c):
    try: corre(f, *c)
    except tipo: return True
    return False
vale("capítulo 1: el taller", "Gana Carla" in corre("01/mejora", ("n[-1] - n[0]", "n[-1] / n[0]")) and falla(ZeroDivisionError, "01/mejora", ("n[-1] - n[0]", "n[-1] / n[0]"), ("[5, 6", "[0, 6")) and "Gana Ana" in corre("01/mejora", ("n[-1] - n[0]", "n[-1] - sum(n[:-1]) / 3")) and 8.5 - sum(NT["Ana"][:-1]) / 3 == 2.5)
S0 = W["sobra"][0]; g = -(-42 // 8); t = -(-g // 3); vale("capítulo 1: la academia", (g, t, 9 + t * 1.5, 42 * 12) == (6, 2, 12, 504) and [x in y["respuesta"] for x, y in zip(("6 grupos", "2 turnos", "12:00", "504 €"), S0["preguntas"])] == [True] * 4 and all(set(p["usa"]) <= set(S0["datos"]) for p in S0["preguntas"]) and set(S0["datos"]) - set(S0["preguntas"][2]["usa"]) == {"paga"})
Z = W["disfraz"][0]; vale("capítulo 1: los disfraces", len(Z["historias"]) == 6 and sorted(h["es"] for h in Z["historias"]) == sorted([*Z["problemas"]] * 2))
racha = lambda l: max(len(x) for x in "".join(map(str, l)).split("0")); sube = lambda n: max(n[j] - n[i] for i in range(len(n)) for j in range(i + 1, len(n)))
vale("capítulo 1: soluciones", racha([1, 1, 0, 1, 1, 1, 0, 1]) == 3 and racha([0, 0]) == 0 and quien(lambda n: max(n) - min(n)) == "Biel" and max(NT["Biel"]) - min(NT["Biel"]) == 5 and 9 - 3 == 6 > 5 and quien(sube) == "Biel" and sube(NT["Biel"]) == 5 and sube([9, 7, 5, 3]) == -2)
ME = {k: f for k, _, f, _ in U.REGLAS}; es = U.coma; BI, AN = NT["Biel"], NT["Ana"]; baja = [9, 7, 5, 3]; j, i = max(((y, x) for x in range(4) for y in range(x + 1, 4)), key=lambda p: BI[p[0]] - BI[p[1]]); D0 = S0["datos"]
frases("capítulo 1", f"Dura {racha([1, 1, 0, 1, 1, 1, 0, 1])} días", f"Gana {quien(lambda n: max(n) - min(n))}, con {es(max(BI))} − {es(min(BI))} = {es(max(BI) - min(BI))}", f"se lleva un {max(baja) - min(baja)}, y", f"Gana {quien(lambda n: n[-1] - sum(n[:-1]) / 3)}: `return n[-1] - sum(n[:-1]) / 3` le da {es(AN[-1])} − {es(sum(AN[:-1]) / 3)} = {es(AN[-1] - sum(AN[:-1]) / 3)}",
       f"Gana {quien(sube)}, con {es(sube(BI))}: del {es(BI[i])} al {es(BI[j])}", f"Una es {str(sube(baja)).replace('-', '−')}, la menos mala", "Cámbialo por `return n[-1] / n[0]`")
vale("capítulo 1: los datos de la academia", [int("".join(c for c in D0[k] if c.isdigit())) for k in ("abre", "aulas", "alumnos", "tope", "dura", "paga")] == [900, 3, 42, 8, 90, 12])
# Capítulo 2: contar pasos
T = lee("capitulos/02-pasos.md"); F = U.FORMULAS; P2 = {k: lee(f"programas/02/{k}.py") for k in ("parejas", "apuntar")}; par = lambda n: n * (n - 1) // 2
vale("capítulo 2: las fórmulas son las de verdad", all(f(n) == U.DE_VERDAD[k](n) for k, f in F.items() for n in ((1, 2, 3, 8, 11) if k == "grupos" else (1, 2, 3, 10, 64, 100, 130))))
J = lee("widgets/crece.mjs"); vale("capítulo 2: el visualizador usa las mismas", "5 * (Math.floor(Math.log2(n)) + 1) + 4" in J and "3 * n + 3" in J and "n * n + n + 2" in J and "2 ** (n + 1) + 3" in J)
vale("capítulo 2: los programas del texto", all(P2[k].split("\n\nprint")[0] in T for k in P2))
vale("capítulo 2: la fiesta", par(5) == 10 and par(10) == 45 and "**45**" in T)
vale("capítulo 2: la tabla", all(re.search(rf"^\| {miles(n)} \| (\*\*)?{miles(F['parejas'](n))} pasos(\*\*)? \| {miles(F['apuntar'](n))} pasos \|$", T, re.M) for n in (2, 100, 1000, 10 ** 6)) and F["parejas"](10 ** 6) / 1e7 > 86400 and F["apuntar"](10 ** 6) / 1e7 < .5)
vale("capítulo 2: por mitades", F["mitades"](20) == 29 and F["mitades"](40) == 34 and "cuesta 29 pasos con 20 datos" in T)
vale("capítulo 2: los grupos", 2 ** 10 == 1024 and 2 ** 20 == 1024 ** 2 > 10 ** 6)
vale("capítulo 2: lo que pesa", [round(100 * n * n / F["parejas"](n), 1) for n in (10, 100, 1000)] == [89.3, 99.0, 99.9] and all(x in T for x in ("| 12 | el 89 % |", "| 102 | el 99 % |", "| 1002 | el 99,9 % |")))
vale("capítulo 2: lo que esconde una línea", U.por_dentro(1000, True) == par(1000) == 499500 and U.por_dentro(1000, False) == 0 and U.pasos("02/apuntar", "repetido", range(1000), cambia=lambda t: t.replace("set()", "[]").replace(".add(", ".append(")) == F["apuntar"](1000) == 3003)
vale("capítulo 2: soluciones", round(F["parejas"](100) / F["apuntar"](100)) == 33 and 3200 * 4 == 12800 and U.pasos("02/parejas", "repetido", [5, 5, 1, 2]) == 6 and all((n + 1) + n * (n - 1) + n + 1 == F["parejas"](n) for n in range(1, 50)))
CB = H.pasos_mejor(40, [1, 2, 5, 10])
frases("capítulo 2", f"hacen falta {par(5)} apretones", f"hacen falta **{par(10)}**", f"Con 10 cosas hay {2 ** 10} grupos", f"**{2 ** 10} por {2 ** 10}**", f"también: {F['apuntar'](1000)} con mil", f"son {miles(U.por_dentro(1000, True))} comparaciones", f"1. {miles(F['parejas'](100))} y {F['apuntar'](100)}. Unas {round(F['parejas'](100) / F['apuntar'](100))} veces",
       f"Con 400 dará {miles(3200 * 4)}.", "cuesta n² + n + 2 pasos. Pista", "exactamente n² + n + 2 pasos", f"Da {U.pasos('02/parejas', 'repetido', [5, 5, 1, 2])} pasos", "`[5, 5, 1, 2]`", f"son {H.pasos_de('cambio', 40, [1, 2, 5, 10])} pasos contra {miles(CB // 10 ** 6)} millones")
# Capítulo 3: probarlo todo
T = lee("capitulos/03-todo.md"); CL = [(a, b, c) for a in range(10) for b in range(10) for c in range(10)]; K = [8, 7, 6, 5, 4]; pr = H.itertools.product; RP = [abs(sum(K) - 2 * sum(k for k, v in zip(K, c) if v)) for c in pr((0, 1), repeat=5)]
vale("capítulo 3: la maleta", [c for c in CL if sum(c) == 20 and c[1] == 2 * c[0]] == [(4, 8, 8)] and corre("03/candado") == "4 8 8\n" and lee("programas/03/candado.py").strip() in T)
a = b = 0
for k in K: a, b = (a + k, b) if a <= b else (a, b + k)
vale("capítulo 3: las cajas", conf(T, "reparto")[0]["cajas"] == K and (max(a, b), min(a, b)) == (17, 13) and len(RP) == 32 and min(RP) == 0 == abs((8 + 7) - (6 + 5 + 4)) and RP == RP[::-1] and RP.count(0) == 2)
JZ = U.juez(); vale("capítulo 3: el juez", sum(k <= 5 for k in JZ) >= 2000 and len(JZ) == 4000 and "Intento" in corre("03/juez") and corre("03/juez", ("return orden[-1] * orden[-2]", "return max(orden[-1] * orden[-2], orden[0] * orden[1])")) == "")
import math
vale("capítulo 3: el muro", miles(math.factorial(20)) in T and 7000 < math.factorial(20) / 1e7 / 31557600 < 8000 and 1e5 < 2 ** 20 < 1e7 and abs(math.log2(1000) + 30 - conf(T, "adivina")[0]["barras"][1]["n"]) < .01)
vale("capítulo 3: soluciones", 5 ** 4 == 625 and sum(len(set(c)) == 3 for c in CL) == 720 and [c for c in range(21) if 4 * c + 2 * (20 - c) == 56] == [8] and [10 * a + b for a in range(1, 10) for b in range(1, 10) if 11 * (a + b) == 132] == [39, 48, 57, 66, 75, 84, 93] and 5 < 26 ** 8 / 1e7 / 3600 < 6 and 290 < 26 ** 12 / 1e7 / 31557600 < 310 and 4e5 < 26 ** 4 < 5e5 and round(26 ** 8 / 1e6) == 208827)
SU, CA, PA, RE = 20, 20, 56, 132; co = [c for c in range(CA + 1) if 4 * c + 2 * (CA - c) == PA][0]; rev = [10 * x + y for x in range(1, 10) for y in range(1, 10) if 11 * (x + y) == RE]; med = sorted(JZ)[len(JZ) // 2 - 1]; mil = lambda k: {5: "cinco", 7: "siete"}.get(k, str(k))
frases("capítulo 3", f"**sumaban {SU}**", f"¿cuántas suman {SU}?", f"Ver si suma {SU}", f"Sale {max(a, b)} contra {min(a, b)}. Se llevan {abs(a - b)} kg", f"«Probar los {2 ** len(K)}»", f"¿Por qué {2 ** len(K)}?", f"has visto {2 ** len(K)} repartos", f"**en los {mil(med)} primeros intentos**", f"más de {mil(int(math.factorial(20) / 1e7 / 31557600 / 1000))} mil años",
       f"1. {miles(10 ** 4)}, diez por cada cifra", f"5·5·5·5 = {5 ** 4}", f"Son {sum(len(set(c)) == 3 for c in CL)}. La primera", f"10·9·8 = {10 * 9 * 8}", f"Con 6 cajas, {2 ** 6}. Con 10, {2 ** 10}. Basta con mirar la mitad, {2 ** 5} y {2 ** 9}", f"De {math.factorial(4)} maneras: 4·3·2·1", f"los otros tres: {math.factorial(3)}", f"Se cuentan {CA} cabezas y {PA} patas", f"De 0 a {CA} conejos: **{CA + 1} casos**",
       f"Con {co} conejos y {CA - co} gallinas salen {4 * co} + {2 * (CA - co)} = {PA} patas", f"da {RE}.", f"{', '.join(map(str, rev[:-1]))} y {rev[-1]}", f"A + B = {RE // 11}", f"unos {miles(round(26 ** 8 / 1e9) * 1000)} millones: menos de {math.ceil(26 ** 8 / 1e7 / 3600)} horas", f"unos {round(26 ** 12 / 1e7 / 31557600, -2):.0f} años")
vale("capítulo 3: los repartos del apartado 3", 26 ** 4 == 456976 and len(rev) == 7 and "Siete: " in T)
# Capítulo 4: por qué funciona siempre
T = lee("capitulos/04-siempre.md"); n4, r4 = U.pell(991)
vale("capítulo 4: el que falla", str(n4) == conf(T, "cuadrados")[0]["falla"] and len(str(n4)) == 29 and r4 ** 2 == 991 * n4 ** 2 + 1 and "**29 cifras**" in T and not any(U.cuadrado(991 * k * k + 1) for k in range(1, 200001)) and round(n4 / 1e7 / 31557600 / 1e12) == 38 and "**38 billones de años**" in lee("widgets/cuadrados.mjs"))
vale("capítulo 4: la cuenta que da el primero", all(U.pell(d)[0] == next(k for k in range(1, 20001) if U.cuadrado(d * k * k + 1)) for d in range(2, 60) if not U.cuadrado(d) and U.pell(d)[0] <= 20000))
TB = {k: U.tablero(k, {(0, 0), (k - 1, k - 1)}) for k in (4, 6, 8)}; vale("capítulo 4: el tablero", all(f"| {k} × {k} | {miles(v[1])} | {v[0]} |" in T for k, v in TB.items()) and all(v[0] == 0 for v in TB.values()) and U.tablero(8)[0] == 12988816 and sum((i + j) % 2 for i in range(8) for j in range(8)) == 32)
X = js("datos/04/promesa.json"); vale("capítulo 4: las promesas", all(p["cumple"] for p in X["buena"]["pasos"][1:]) and X["mala"]["pasos"][1]["cumple"] is False and X["suerte"]["pasos"][-1]["mayor"] == X["suerte"]["es"] and falla(AssertionError, "04/promesa", ("mayor = lista[0]", "mayor = 0")))
vale("capítulo 4: Collatz", (lambda q: "\n".join(x[4:] for x in q.split("\n")[2:7]) in T and "Son cinco líneas" in T and "\n".join(x[4:] for x in q.split("\n")[2:7]).count("\n") == 4)(lee("programas/04/collatz.py")) and corre("04/collatz").split() == ["6", "8", "7", "16", "27", "111"] and len(str(2 ** 71)) == 22 and [len(U.collatz(k)) - 1 for k in (6, 7, 27)] == [8, 16, 111] and ", ".join(map(str, U.collatz(7))) + ". Son 16 pasos" in T)
vale("capítulo 4: soluciones", U.tablero(4, {(0, 0), (0, 3)})[0] > 0 and U.tablero(5, {(0, 0)})[0] == 192 and U.tablero(5, {(0, 1)})[0] == 0 and all(U.primo(k * k + k + 41) for k in range(40)) and 40 * 40 + 40 + 41 == 41 * 41 and 41 * 41 + 41 + 41 == 41 * 43)
clara = lambda k, q: sum((i + j) % 2 == 0 for i in range(k) for j in range(k) if (i, j) not in q); E8 = {(0, 0), (7, 7)}; cl = clara(8, E8); mx = lee("programas/04/promesa.py"); SE = U.collatz(7)
frases("capítulo 4", "luego por 991, y suma 1", f"quedan {4 * 4 - 2} casillas, justo para {(4 * 4 - 2) // 2} fichas", f"quedan {max(cl, 62 - cl)} de un color y {min(cl, 62 - cl)} del otro", f"hay {clara(5, ())} de un color y {25 - clara(5, ())} del otro", f"hay {U.tablero(5, {(0, 0)})[0]} maneras", f"un número de {len(str(2 ** 71))} cifras", f"41·41 + 41 + 41 = 41·{(41 * 41 + 41 + 41) // 41}", f"{', '.join(map(str, SE))}. Son {len(SE) - 1} pasos",
       "mayor = lista[0]\nfor x in lista:\n    if x > mayor:\n        mayor = x\n")
vale("capítulo 4: el visualizador de los cuadrados usa el 991", "991" in lee("widgets/cuadrados.mjs") and "mayor = lista[0]" in mx)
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
