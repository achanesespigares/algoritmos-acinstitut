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
    for x in re.findall(r"^\s*(?:\d+\.|-)\s+\d+\.\s.{0,30}", t, re.M): dice(f"«{x.strip()}» sale como una lista dentro de otra")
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
lee = lambda f: (RAIZ / f).read_text("utf-8").replace("\u00a0", " "); js = lambda f: json.loads(lee(f)); miles = lambda k: f"{k:,}".replace(",", "\u202f") if k > 9999 else str(k)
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
# Parte II: buscar y ordenar
import datos2 as V, statistics
for f, h in V.DATOS.items(): vale(f"{f} es lo que sale hoy", js(f) == json.loads(json.dumps(h())))
codigo = lambda f: V.corta(f).split("\n\n")      # los trozos de un programa, para ver que el texto enseña los mismos
def suelto(nombre):      # la función que enseña el capítulo T y no está en programas/
    e = {}; exec(next(b for b in re.findall(r"```python\n(.*?)```", T, re.S) if f"def {nombre}(" in b), e); return e[nombre]
doblar = lambda n: n.bit_length()      # miradas, como mucho, con n datos
# Capítulo 5: por mitades
class Lista(list):      # apunta qué sitios se miran
    def __getitem__(s, i): s.vistos.add(i); return list.__getitem__(s, i)
BU = V.programa("05/busca")["busca"]
def mirados(x, n): l = Lista(range(n)); l.vistos = set(); BU(x, l); return len(l.vistos)
T = lee("capitulos/05-mitades.md"); SO = V.SOCIOS; mi = lambda x: V.miradas(x, SO)[0]; llega = lambda k: sum(math.ceil(g / k) for g in V.GRUPOS)
vale("capítulo 5: el programa del texto", codigo("05/busca")[0] in T and all(V.pasos("02/mitades", "esta", n, range(n)) == 5 * doblar(n) + 4 for n in (20, 1000)))
W = {w: conf(T, w) for w in ("frontera", "adivina", "adivino")}; cuantas = [len(mi(x)) for x in SO]
vale("capítulo 5: las miradas", all(max(mirados(x, n) for x in range(-1, n + 1)) == doblar(n) for n in (15, 100, 1000, 2000, 2048)) and W["adivino"][0]["hasta"] == [100, 1000, 10 ** 6] and [doblar(h) for h in W["adivino"][0]["hasta"]] == [7, 10, 20])
frases("capítulo 5", "Siete preguntas con cien números. Diez con mil. **Veinte con un millón.**", f"multiplicar por {2 ** 10}", *[f"| {miles(n)} | {miles(n)} miradas | {'**' * (n == 10 ** 9)}{doblar(n)} miradas{'**' * (n == 10 ** 9)} |" for n in (1000, 10 ** 6, 10 ** 9)],
       f"de {', '.join(map(str, V.GRUPOS[:3]))} y {V.GRUPOS[3]} exámenes", "Tienes diez días", f"Hay {max(V.GRUPOS)} números que probar", f"De media encuentra **{round(statistics.mean(V.desordenada()))}**. De los otros {15 - round(statistics.mean(V.desordenada()))}",
       "1. El 41, el 17, el 29 y el 24.", f"Con dos, {cuantas.count(2)}: el {' y el '.join(str(x) for x in SO if len(mi(x)) == 2)}. Con tres, {cuantas.count(3)}. Con cuatro, {cuantas.count(4)}.", f"Con 2000, {doblar(2000)}. Con 2048, {doblar(2048)}", f"Es {math.isqrt(2 * 10 ** 6)}, porque", f"= {miles(1414 ** 2)}", f"Entre 1 y 2000 son {doblar(2000)} preguntas", "8. Con 14.", f"= {sum(range(1, 15))}, que ya cubre")
vale("capítulo 5: la frontera", W["frontera"][0]["grupos"] == V.GRUPOS and W["frontera"][0]["dias"] == V.DIAS and min(k for k in range(1, 33) if llega(k) <= 10) == 13 == int(corre("05/frontera")) and llega(16) <= 10 < llega(8) and 2 ** 5 == max(V.GRUPOS) and min(k for k in range(1, 33) if llega(k) <= 19) == 6 == int(corre("05/frontera", ("dias = 10", "dias = 19"))) and min(k for k in range(1, 33) if llega(k) <= 18) > 6)
b = W["adivina"][0]; vale("capítulo 5: la lista más larga", [x["n"] for x in b["barras"]] == [doblar(n) for n in (1000, 10 ** 6, 10 ** 9, 8 * 10 ** 9)] and b["opciones"][b["acierto"]] == str(doblar(8 * 10 ** 9)))
pri = suelto("primero"); import bisect, random
vale("capítulo 5: el primero de los repetidos", all(pri(x, l) == bisect.bisect_left(l, x) and pri(x + 1, l) - pri(x, l) == l.count(x) for s in range(200) for l in [sorted(random.Random(s).choices(range(9), k=s % 13))] for x in range(10)))
vale("capítulo 5: el taller", corre("05/busca", ("[3, 8, 11, 17, 24, 29, 35, 41, 46, 52, 60, 64, 73, 85, 92]", "[3, 8, 11, 17, 24, 29, 35, 85, 46, 52, 60, 64, 73, 41, 92]")).split("\n")[0] == "None")
def bombillas(k, p): return p if k == 1 or p < 2 else 1 + min(max(tira_[k - 1][x - 1], tira_[k][p - x]) for x in range(1, p + 1))
tira_ = {1: list(range(101)), 2: []}
for p_ in range(101): tira_[2].append(bombillas(2, p_))
vale("capítulo 5: soluciones 1, 4, 5 y 8", [SO[m["m"]] for m in mi(24)] == [41, 17, 29, 24] and min(k for k in range(1, 100) if 20 * 10 ** 6 + 20 * k < k * 10 ** 6) == 21 and 20 * 20 == 400 and 1415 ** 2 > 2 * 10 ** 6 and tira_[2][100] == 14 and doblar(100) == 7)
# Capítulo 6: las cartas
T = lee("capitulos/06-cartas.md"); CP = lambda l: V.pasos("06/cartas", "ordena", list(l)); az = random.Random(6); MM = V.MANO
vale("capítulo 6: el programa, las cartas y la cuenta", codigo("06/cartas")[0] in T and conf(T, "mano")[0]["cartas"] == conf(T, "cruces")[0]["cartas"] == MM and all(CP(l) == V.CARTAS(len(l), V.cruces(l)) for l in [MM, *[az.sample(range(99), k) for k in range(1, 40)]]) and "5 * N - 4 + 3 * c" in lee("widgets/cruces.mjs"))
mete = lambda l: [sum(y > x for y in l[:i]) for i, x in enumerate(l)]; NU = [*range(1000), 499.5]; mit = lambda n: f"{V.CARTAS_MEDIA(n):.0f}"
frases("capítulo 6", f"Son {V.cruces(MM)}. Y más de la mitad por culpa del {MM[-1]}", f"Otra vez {V.cruces(MM)}, y", "**5n − 4 pasos, más 3 por cada cruce**", *[f"| {n} | {miles(V.CARTAS(n, 0))} pasos | {miles(int(mit(n)))} pasos | {miles(V.CARTAS_PEOR(n))} pasos |" for n in (100, 200, 400)], f"son casi {math.ceil(V.CARTAS_MEDIA(10 ** 6) / 1e7 / 3600)} horas",
       f"Son {V.cruces(NU)} cruces, y las cartas acaban en {V.CARTAS(1001, V.cruces(NU))} pasos", f"necesita {miles(V.MEZCLA(1001, V.comparaciones(NU)[1]))} para", f"Sale `{sorted(['Nora', 'nuria', 'Ángel', 'Zoe'])}`", f"sale `{sorted(['10', '9', '2'])}`", "Se corren 6: una al entrar el 1, una con el 4, dos con el 2 y dos con el 3", "5·5 − 4 + 3·6 = 39 pasos", "Con diez, 45: todas las parejas. Con cien, 4950", "son 36 pasos", "las que pueden, 28, para nada: 120 pasos", "20 cruces. Sin cruces serían 5·20 − 4 = 96 pasos", f"`{sorted(['9.5', '10', '7'])}`", "De 5 maneras")
vale("capítulo 6: la mano", mete(MM)[-1] == 5 > V.cruces(MM) / 2 and len(MM) == 6)
vale("capítulo 6: al azar, la mitad de las parejas", abs(statistics.mean(V.cruces(az.sample(range(99), 12)) for _ in range(4000)) - 33) < .6)
ig = U.pasos("06/cartas", "ordena", [5] * 8, cambia=lambda _: V.corta("06/cartas").replace("> carta", ">= carta"))
vale("capítulo 6: soluciones", mete([5, 1, 4, 2, 3]) == [0, 1, 1, 2, 2] and CP([5, 1, 4, 2, 3]) == 39 and V.cruces(range(10, 0, -1)) == 45 and CP([5] * 8) == 36 and ig == 120 and (156 - 96) // 3 == 20 and sum(range(10)) == 45 and sum(V.cruces(p) == 14 for p in H.itertools.permutations(range(6))) == 5)
# Capítulo 7: mezclar
T = lee("capitulos/07-mezcla.md"); ME7 = lambda l: V.pasos("07/mezcla", "ordena", l); k7 = conf(T, "mezcla")[0]; NI = js("datos/07/niveles.json"); CU = js("datos/07/cuando.json"); hasta = max(p["n"] for p in CU["puntos"] if p["cartas"] < p["mezcla"])
vale("capítulo 7: los programas del texto", all(x in T for x in codigo("07/mezcla")) and len(codigo("07/mezcla")[1].split("\n")) == 5)
vale("capítulo 7: la cuenta exacta", all(ME7(l) == V.MEZCLA(len(l), V.comparaciones(l)[1]) for l in [az.sample(range(999), k) for k in (1, 2, 3, 7, 8, 21, 64, 100)]) and all(V.comparaciones(l)[1] <= V.peor(len(l)) for l in [az.sample(range(999), k) for k in range(1, 90)]) and max(V.comparaciones(list(p))[1] for p in H.itertools.permutations(range(7))) == V.peor(7))
frases("capítulo 7", f"Como mucho, {len(k7['a']) + len(k7['b']) - 1}. Cada", *[f"| {miles(n)} | {miles(int(mit(n)))} pasos | {'**' * (n > 9999)}{miles(V.MEZCLA_PEOR(n))} pasos{'**' * (n > 9999)} |" for n in (100, 1000, 10 ** 6)], f"las cartas tardan casi {math.ceil(V.CARTAS_MEDIA(10 ** 6) / 1e7 / 3600)} horas", "**menos de 9 segundos**", "**4 por cada comparación, más 10n − 8**", f"con {CU['veces']} listas al azar", f"Hasta {hasta} números, **gana el lento**", "Con 8 datos son 3 filas. Con mil, 10. Con un millón, 20.",
       "1. 5: 1 con 2, 4 con 2, 4 con 3, 4 con 9 y 6 con 9", "2. 4, si un montón", "Con 16, 4. Con 100, 7", f"Hace {V.comparaciones(list(range(8)))[1]}, en vez de las {V.peor(8)} del peor caso", "199 para los dos primeros, y 299 para juntar 200 con 100. En total, 498", f"24 − 7 = {V.peor(8)}", f"sino {V.peor(8)}?")
vale("capítulo 7: las filas y el tiempo", len(NI["sube"]) == 3 and all(sum(s["comparaciones"]) < 8 for s in NI["sube"]) and [(n - 1).bit_length() for n in (8, 1000, 10 ** 6, 16, 100)] == [3, 10, 20, 4, 7] and V.MEZCLA_PEOR(10 ** 6) / 1e7 < 9 and all((p["cartas"] < p["mezcla"]) == (p["n"] <= hasta) for p in CU["puntos"]))
CL7 = conf(T, "empates")[0]["clase"]; vale("capítulo 7: los empates", [x[0] for x in CL7] == sorted(x[0] for x in CL7) and sum(x[1] == 7 for x in CL7) == 3 and "x[1] <= y[1] : x[1] < y[1]" in lee("widgets/empates.mjs"))
vale("capítulo 7: soluciones", V.comparaciones_de([1, 4, 6], [2, 3, 9]) == 5 and V.comparaciones_de([1, 2, 3, 4], [5, 6, 7, 8]) == 4 and 199 + 299 == 498)
# Capítulo 8: repartir
T = lee("capitulos/08-reparte.md"); AZ = js("datos/08/azar.json"); q8 = lambda l, e: 0 if len(l) < 2 else (lambda p: len(l) - 1 + q8([x for x in l if x < p], e) + q8([x for x in l if x > p], e))(e(l)); medio = lambda l: sorted(l)[(len(l) - 1) // 2]; n8 = conf(T, "llamas")[0]["n"]; a8 = conf(T, "elige")[0]["alturas"]
cod8 = V.corta("08/reparte"); p8 = lambda s, x: U.pasos("08/reparte", "ordena", list(range(200)), cambia=lambda _: cod8.replace("seed(8)", f"seed({s})").replace("choice(lista)", x)); m8 = statistics.mean(p8(s, "choice(lista)") for s in range(40)); u8 = p8(1, "lista[0]")
vale("capítulo 8: el programa del texto", codigo("08/reparte")[2] in T)
frases("capítulo 8", f"Si aciertas siempre con el de en medio, {q8(a8, medio)}. Si vas señalando a los de los extremos, {q8(a8, min)}.", f"Sale a {n8 * (n8 - 1) // 2} comparaciones", f"el peor ha hecho {AZ['mas']} comparaciones. Lo peor posible son {AZ['peor']}", f"salen {AZ['media']} comparaciones", f"### De dónde sale el {AZ['media']}", f"**{V.media(100):.2f}**".replace(".", ","), f"**{miles(1000 * 999 // 2)} comparaciones**", "son 999: un reparto",
       f"1. Son {q8([4, 7, 1, 9, 3], lambda l: l[0])}. El 4", f"Como poco, {q8(list(range(15)), medio)}: 14", f"Como mucho, {q8(list(range(15)), min)}.", "3. El 3 o el 5", f"ronda los {round(m8, -2):.0f}. Con el primero son más de {miles(u8 // 1000 * 1000)}: {'once' if u8 // m8 == 11 else '?'} veces más", "Dos y dos tercios", "8. 2 de cada 5")
vale("capítulo 8: el sorteo", AZ["veces"] == 10000 and AZ["n"] == 100 and round(V.media(100)) == AZ["media"] and abs(sum(2 / (d + 1) * (100 - d) for d in range(1, 100)) - V.media(100)) < 1e-6 and 2 / 10 == 2 / (9 + 1) and abs(V.media(3) - 8 / 3) < 1e-9)
L8 = [2, 1, 3, 5, 9, 7]; vale("capítulo 8: soluciones", [x for i, x in enumerate(L8) if all(y < x for y in L8[:i]) and all(y > x for y in L8[i + 1:])] == [3, 5] and q8(list(range(15)), medio) == 14 + 2 * 6 + 4 * 2 and 15 * 14 // 2 == 105 and 2 / (9 - 5 + 1) == 2 / 5)
def juntos(n):      # los que empatan, con los mayores: cada reparto solo aparta al elegido
    c = 0
    while n > 1: c += n - 1; n -= 1
    return c
vale("capítulo 8: los repetidos", juntos(1000) == 499500 and V.pasos("08/reparte", "ordena", [7] * 1000) < 6000)
# Capítulo 9: el límite
T = lee("capitulos/09-limite.md"); fac = math.factorial; cif = lambda n: math.floor(math.lgamma(n + 1) / math.log(10)) + 1; G20 = 2 ** 20
vale("capítulo 9: los programas del texto", codigo("09/cajones")[0] in T and all(V.pasos("09/cajones", "ordena", [5] * n) == 2 * n + 27 for n in (1, 30, 100)) and "2 * N + 27" in lee("widgets/cajones.mjs"))
fila9 = lambda n, o, m, p: f"| {miles(n)} | {o} | {miles(m)} | {p} |"
frases("capítulo 9", f"hay {fac(4)} órdenes posibles", f"2·2·2·2 = {2 ** 4} respuestas", *[fila9(n, o, V.minimo(n), V.peor(n)) for n, o in ((4, miles(fac(4))), (8, miles(fac(8))), (16, f"unos {fac(16) / 1e12:.0f} billones"))], fila9(1000, f"de {len(str(fac(1000)))} cifras", V.minimo(1000), V.peor(1000)), fila9(10 ** 6, f"de {miles(cif(10 ** 6))} cifras", V.minimo_grande(10 ** 6), f"**{miles(V.peor(10 ** 6))}**"), f"en un {V.peor(10 ** 6) / V.minimo_grande(10 ** 6) * 100 - 100:.1f} %".replace(".", ","),
       f"son {miles(2 * 10 ** 6 + 27)} pasos. Mezclando eran más de {V.MEZCLA_PEOR(10 ** 6) // 10 ** 6} millones", f"Con 12 cosas hay {miles(fac(12))} órdenes. Con 29 preguntas se distinguen {miles(2 ** 29)}", f"Hay {fac(3)} órdenes, y hacen falta {V.minimo(3)}, porque con 2 solo se distinguen 4", f"Hay {fac(5)} órdenes. Con 6 preguntas se distinguen 64, y con 7, 128: el límite es {V.minimo(5)}. Mezclar hace {V.peor(5)}", f"Entre {miles(G20)}: veinte", f"Con {miles(G20)} datos, mezclar hace {miles(V.peor(G20))} comparaciones como mucho, y el límite es {miles(V.minimo_grande(G20))}", f"{miles(V.peor(G20) - V.minimo_grande(G20))} entre {miles(G20)}", f"= {2 ** 9 - 1} datos distintos. Los otros {1000 - 2 ** 9 + 1}")
vale("capítulo 9: el límite", V.minimo(4) == V.con_las_justas(4) == 5 and V.con_las_justas(5) == 7 and V.minimo(12) == 29 and 2 ** 29 > fac(12) and V.minimo(1000) == V.minimo_grande(1000) and .4 < (V.peor(G20) - V.minimo_grande(G20)) / G20 < .5 and cif(1000) == len(str(fac(1000))) and conf(T, "ordenes")[0]["cartas"] == [3, 4])
C9 = js("datos/09/cifras.json"); vale("capítulo 9: por cifras", C9["pasadas"][-1]["queda"] == sorted(C9["lista"]) and [318, 325] in C9["pasadas"][-1]["cajones"] and "el 318 y el 325 caen en el mismo cajón" in T and corre("09/cifras", ("95], 3)", "95, 1234], 4)")).strip() == str(sorted([*C9["lista"], 1234])))

# Parte III: ideas que se repiten
import datos3 as X
for f, h in X.DATOS.items(): vale(f"{f} es lo que sale hoy", js(f) == json.loads(json.dumps(h())))
trozo = lambda f: [b for b in re.split(r"\n\n", X.cod(f)) if b.startswith("def ") or b.startswith("sabe")]
def enseña(f, *cuales): return all(any(b.startswith(f"def {c}(") and b in T for b in trozo(f)) for c in cuales)      # el capítulo T enseña esas funciones tal cual
solucion = lambda k: re.search(rf"^{k}\. (.*(?:\n(?!\d+\. |::::|$).*)*)", T.split("## Solucionario")[1], re.M)[1]
# Capítulo 10: partir y juntar
T = lee("capitulos/10-partir.md"); mov = lambda n: len(X.torre(n)); A10 = conf(T, "adivina")[0]; TZ = conf(T, "trozos")[0]; tot = lambda n, k, m=False: sum(X.trozos(n, k, m))
vale("capítulo 10: los programas del texto", enseña("10/torre", "mueve") and enseña("10/potencia", "potencia"))
vale("capítulo 10: la torre", all(mov(n) == 2 ** n - 1 for n in range(1, 9)) and all(X.torre(n)[:2 ** (n - 1) - 1] == [[{0: 0, 1: 2, 2: 1}[x] for x in p] for p in X.torre(n - 1)] and X.torre(n)[2 ** (n - 1) - 1] == [0, 2] for n in range(2, 7)))
vale("capítulo 10: la potencia", all(X.multiplica(n) == (n.bit_length() + bin(n).count("1"), 3 ** n) for n in (1, 2, 13, 20, 100, 1000)) and [x["n"] for x in A10["barras"]] == [1000, X.multiplica(1000)[0]] and A10["opciones"][A10["acierto"]] == "16")
bajar = lambda n: [n] + (bajar(n // 2) if n > 1 else []); corta10 = next(b for b in re.findall(r"```python\n(.*?)```", T, re.S) if b.count("potencia(x, n // 2)") == 4); e10 = {}; exec(corta10, e10)
vale("capítulo 10: la versión corta da lo mismo", e10["potencia"](3, 13) == 3 ** 13 == X.programa("10/potencia")["potencia"](3, 13))
vale("capítulo 10: las tallas del visualizador", TZ["tallas"] == [4, 8, 16] and [(f["trozos"], bool(f.get("menos"))) for f in TZ["formas"]] == [(1, False), (2, False), (3, False), (4, False), (2, True)])
frases("capítulo 10", f"Con tres son {mov(3)}. Con cuatro, {mov(4)}: los {mov(3)} de antes", f"Son {miles(2 ** 64 - 1)} movimientos", f"más de {'quinientos' if 5 <= (2 ** 64 - 1) / 31557600 // 1e11 < 6 else '?'} mil millones de años", "Quieres 3 elevado a 13", f"{', '.join(map(str, bajar(1000)))}. Son {'diez' if len(bajar(1000)) == 10 else '?'} números", f"Con 16 datos, dos de la mitad son {tot(16, 2)} trozos. Dos de uno menos, {miles(tot(16, 2, True))}.", f"son {miles(3 ** 10)} productos en vez de {miles(4 ** 10)}", "con números de 1024 cifras", "Con números de mil cifras son un millón de productos", f"la de antes se llama {X.llamadas(1000)} veces. Esta, **{X.llamadas(1000, 2)}**",
       f"Con cinco discos son {mov(5)} movimientos", f"Con seis, {mov(6)}: el doble y uno más. Con diez, {2 ** 10 - 1}", f"{sum(1 for i, _ in enumerate(X.torre(4)) if i % 2 == 0)} de las {mov(4)}. Uno sí y otro no", f"3. Hace {X.multiplica(20)[0]}. El exponente baja así: {', '.join(map(str, bajar(20)))}. Son cinco números, y dos son impares: 5 + 2", "Seis rondas, porque 64 se parte en dos seis veces. Y 63 partidos", "Haces 7: cuatro, dos y una", "2·4 = 8, 3·1 = 3 y (2 + 3)·(4 + 1) = 25. Lo que falta es 25 − 8 − 3 = 14. Y 800 + 140 + 3 = 943")
def chico(n):      # los movimientos del disco pequeño, siguiendo la torre
    P = [list(range(n, 0, -1)), [], []]; c = 0
    for a, b in X.torre(n): d = P[a].pop(); c += d == 1; assert not P[b] or P[b][-1] > d; P[b].append(d)
    return c, P[2] == list(range(n, 0, -1))
def vecinos(n):      # la torre en la que solo se pasa al poste de al lado, buscando lo más corto
    d, q = {(0,) * n: 0}, [(0,) * n]
    for s in q:
        for i, x in enumerate(s):
            if x in s[:i]: continue
            for y in (x - 1, x + 1):
                if 0 <= y < 3 and y not in s[:i]:
                    u = s[:i] + (y,) + s[i + 1:]
                    if u not in d: d[u] = d[s] + 1; q.append(u)
    return d[(2,) * n]
vale("capítulo 10: soluciones", chico(4) == (8, True) and falla(RecursionError, "10/potencia", ("    if n == 0:\n        return 1\n", "")) and 23 * 41 == 943 and [vecinos(n) for n in (1, 2, 3)] == [2, 8, 26] and "8. Son 26. Para" in T and "Salen 2, 8 y 26" in T and all(3 ** n - 1 == vecinos(n) for n in (1, 2, 3, 4)))
vale("capítulo 10: los productos", X.productos("10/producto", 47, 86) >= 3 and all(a * b == X.programa("10/producto")["producto"](a, b) for a, b in ((47, 86), (23, 41), (98, 76), (12345678, 87654321))) and conf(T, "cruz")[0]["parejas"] == [[47, 86], [23, 41], [98, 76]] and "4·8, 4·6, 7·8 y 7·6" in T)
# Capítulo 11: dos dedos
T = lee("capitulos/11-dedos.md"); PX = X.PRECIOS; N11 = len(PX); tod = lambda n: n * (n - 1) // 2; W = {w: conf(T, w)[0] for w in ("dedos", "ventana")}; sem = [sum(X.KM[i:i + 7]) for i in range(len(X.KM) - 6)]
vale("capítulo 11: los programas del texto y los datos de las piezas", enseña("11/pareja", "pareja") and enseña("11/racha", "racha") and W["dedos"]["precios"] == PX and W["dedos"]["vales"] == [28, 32] and W["ventana"]["km"] == X.KM and W["ventana"]["dias"] == 7 and f"{', '.join(map(str, PX[:-1]))} y {PX[-1]}" in T)
par11 = lambda l, v: sorted(a + b for a, b in H.itertools.combinations(l, 2)).count(v)
vale("capítulo 11: dos dedos no se dejan ninguna", all(bool(X.programa("11/pareja")["pareja"](l, v)) == bool(par11(l, v)) for s in range(60) for l in [sorted(random.Random(s).sample(range(1, 40), 9))] for v in range(5, 70, 3)) and max(len(X.sumas(PX, v)) for v in range(1, 60)) == N11 - 1)
frases("capítulo 11", "Son 29 €. Te pasas.", f"Puedes probar las {tod(N11)} parejas", f"{'Seis' if len(X.sumas(PX, 28)) == 6 else '?'} cuentas, y había {tod(N11)} parejas", f"Y lo sabes con {'siete' if len(X.sumas(PX, 32)) == 7 else '?'} cuentas", *[f"| {miles(n)} | {miles(tod(n))} | {miles(n - 1)} |" for n in (8, 1000, 10 ** 6)], f"La mejor semana son {max(sem)} km", f"son {(365 - 30 + 1) * 29} sumas de una manera y {29 + 2 * (365 - 30)} de la otra", f"{'Cuatro' if X.mira_racha()['sale'] == 4 else '?'} canciones. En el programa", f"Con mil libros hay {miles(math.comb(1000, 3))} tríos", f"Son {miles(sum(k - 1 for k in range(2, 1000)))} cuentas, como mucho",
       f"Los cuatro: 8 + 6 − 5 + 1 = {8 + 6 - 5 + 1}. Pues `racha([8, 6, -5, 1], 10)` devuelve **{X.mira_racha([8, 6, -5, 1], 10)['sale']}**", "1. Cinco: 2 + 16, 4 + 16, 7 + 16, 7 + 13 y 9 + 13 = 22", "2. 8, 2 y 6, que suman 16. Las ventanas dan 8, 12, 13 y 16", "3. El 5 y el 11", f"4. Bastan {len('reconocer') // 2}. Un dedo", "5. Tres. Y hacen falta 19 minutos", "Sale 25: se queda a 1 €", "8. 3, 11 y 26. Fijas el 3, y buscas dos que sumen 37")
vale("capítulo 11: la semana y la racha", corre("11/ventana").strip() == str(max(sem)) and len(X.KM) == 28 and all(X.mira_racha(None, c)["sale"] == X.racha_lenta(X.DURAN, c) for c in range(1, 40)) and X.racha_lenta([8, 6, -5, 1], 10) == 4 and X.mira_racha(None, 10)["sale"] == 3 and min(c for c in range(40) if X.mira_racha(None, c)["sale"] >= 6) == 19 and sum(X.DURAN) < 1000)
L11 = [2, 4, 7, 9, 13, 16]; V11 = [4, 1, 3, 8, 2, 6]; vale("capítulo 11: soluciones", [(L11[i], L11[j]) for i, j in X.sumas(L11, 22)] == [(2, 16), (4, 16), (7, 16), (7, 13), (9, 13)] and [sum(V11[i:i + 3]) for i in range(4)] == [8, 12, 13, 16] and {2, 5, 8, 11, 14} & {1, 5, 6, 11, 15} == {5, 11} and "reconocer"[::-1] == "reconocer" and min(abs(a + b - 24) for a, b in H.itertools.combinations(PX, 2)) == 1)
vale("capítulo 11: los tríos", [c for c in H.itertools.combinations(PX, 3) if sum(c) == 40] == [(3, 11, 26)] and {a + b for a, b in H.itertools.combinations(PX, 2) if abs(a + b - 24) == 1} == {25})
# Capítulo 12: volver atrás
T = lee("capitulos/12-atras.md"); R8, R4, R6 = X.reinas(8, True), X.reinas(4, True), X.reinas(6, True); RA = js("datos/12/ramas.json")["pasos"]; SU = js("datos/12/sudoku.json"); esc12 = sum(n > 0 for _, n in SU["pasos"]); hue = sum(x == 0 for f in SU["tablero"] for x in f); cp = {n: X.reinas(n, True)["sale"] for n in (4, 5, 6, 8)}
vale("capítulo 12: los programas del texto", enseña("12/reinas", "coloca") and conf(T, "reinas")[0]["maneras"] == {str(k): v for k, v in cp.items()} and all(x in X.cod("12/todas") for x in ("soluciones.append(puestas)",)))
frases("capítulo 12", f"hay {cp[8]} maneras de poner ocho reinas", f"| Ocho casillas cualesquiera | {miles(math.comb(64, 8))} |", f"| Una reina en cada fila | {miles(8 ** 8)} |", f"| Volviendo atrás | **{R8['tableros']}** |", f"ninguno de los {miles(8 ** 6)} tableros", f"{'Ocho' if sum(p['que'] == 'pone' for p in RA) == 8 else '?'} reinas puestas y {'cuatro' if sum(p['que'] == 'quita' for p in RA) == 4 else '?'} quitadas", f"Tenía {hue} huecos, y ha escrito {esc12} números. Los {esc12 - hue} de más", "Con seis reinas hay cuatro maneras, y salen cuatro. Ahora míralas: `[[], [], [], []]`",
       f"1. `{X.reinas(5)['sale']}`. Ninguna", "3. Cinco: `((()))`, `(()())`, `(())()`, `()(())` y `()()()`", "4. De dos: 8 + 4 + 3 y 6 + 5 + 4", f"5. {4 ** 4}, que son 4·4·4·4. Volviendo atrás, se miran {R4['tableros']}", f"7. De {miles(math.factorial(8))}", "Salen 46. Las otras 46")
T8 = X.corre("12/todas", ("N = 6", "N = 8"), ("soluciones.append(puestas)", "soluciones.append(puestas[:])"), ("print(soluciones)", ""))[0]["soluciones"]
def giros(s):
    c, r = tuple(s), []
    for _ in range(4): c = tuple(len(s) - 1 - c.index(i) for i in range(len(s))); r += [c, c[::-1]]
    return min(r)
vale("capítulo 12: las reinas", len(T8) == 92 and sum(s[0] < 4 for s in T8) == 46 and len({giros(s) for s in T8}) == 12 and "quedan **12**" in T and X.reinas(5)["tableros"] == 6 and cp[6] == 4 and X.reinas(2, True)["sale"] == X.reinas(3, True)["sale"] == 0 and all(s[0] not in (0, 3) for s in X.corre("12/todas", ("N = 6", "N = 4"), ("append(puestas)", "append(puestas[:])"))[0]["soluciones"]))
vale("capítulo 12: la grieta", X.corre("12/reinas", ("            puestas.pop()\n", ""))[1].startswith("False") and X.corre("12/todas")[1].split("\n")[:2] == ["4", "[[], [], [], []]"] and X.corre("12/todas", ("append(puestas)", "append(puestas[:])"))[1].count("[") == 5)
def pocas(t):      # el sudoku, empezando siempre por el hueco con menos opciones
    t, w = [x[:] for x in t], [0, 0]; op = lambda f, c: [n for n in range(1, 10) if all(t[f][k] != n != t[k][c] and t[f // 3 * 3 + k // 3][c // 3 * 3 + k % 3] != n for k in range(9))]
    def r():
        h = [(len(op(f, c)), f, c) for f in range(9) for c in range(9) if not t[f][c]]
        if not h: return True
        _, f, c = min(h)
        for n in op(f, c):
            t[f][c] = n; w[0] += 1
            if r(): return True
            t[f][c] = 0; w[1] += 1
        return False
    return r(), w, t
SP = pocas(SU["tablero"]); vale("capítulo 12: el sudoku", SP[:2] == (True, [49, 0]) and SP[2] == SU["final"] and all(sorted(f) == list(range(1, 10)) for f in [*SU["final"], *zip(*SU["final"])]) and "escribe 49 números y no borra ninguno" in T)
vale("capítulo 12: soluciones", len([s for s in map("".join, H.itertools.product("()", repeat=6)) if s.count("(") == 3 and all(s[:i].count("(") >= s[:i].count(")") for i in range(7))]) == 5 and [c for k in range(6) for c in H.itertools.combinations([8, 6, 5, 4, 3], k) if sum(c) == 15] == [(8, 4, 3), (6, 5, 4)])
# Capítulo 13: podar
T = lee("capitulos/13-podar.md"); AR = js("datos/13/arbol.json"); MA = {k: v["miradas"] for k, v in AR["maneras"].items()}; KM = AR["km"]; TB13 = {f["recados"]: f for f in js("datos/13/tabla.json")}; ent = [min(x for x in f if x) for f in KM]; RV = conf(T, "rival")[0]["jugadas"]
vale("capítulo 13: los programas dicen lo mismo que el dibujo", [corre(f"13/{f}").strip() for f in ("recados", "poda", "optimista")] == [f"31 km, mirando {MA[k]}" for k in ("todo", "paso", "cerca")] and X.lejos(X.SITIOS) == KM and "            total = llevo + km[ruta[-1]][sitio]\n            if total < mejor:\n                busca(ruta + [sitio], total)" in X.cod("13/poda") and "total = llevo + km[ruta[-1]][sitio]\nif total < mejor:\n    busca(ruta + [sitio], total)" in T)
frases("capítulo 13", f"Hay {math.factorial(4)} órdenes posibles, y ya has encontrado uno de {AR['maneras']['todo']['mejor']} km", f"Llevas tres recados, y ya van {KM[0][1] + KM[1][2] + KM[2][4]}", f"Hay {MA['todo']} cosas que mirar", f"{'Diez' if MA['todo'] - MA['paso'] == 10 else '?'} de {MA['todo']}", f"casa → 1 → 2. Son {KM[0][1] + KM[1][2]} km", f"con {ent[3]} km, que es lo que hay", f"Al 4, con {ent[4]}. Y a casa, con {ent[0]}", f"19 + 5 + 4 + 4 = {19 + ent[3] + ent[4] + ent[0]}", f"Mira {MA['falta']} cosas, y no {MA['paso']}", f"Baja a {MA['cerca']}", *[f"| {n} | {miles(TB13[n]['todo'])} | {miles(TB13[n]['paso'])} | {'**' * (n == 10)}{miles(TB13[n]['cerca'])}{'**' * (n == 10)} |" for n in (6, 8, 10)],
       f"hay {miles(X.tres(False)[1])} posiciones que mirar. Podando así son **{miles(X.tres(True)[1])}**", f"se equivoca en **{X.con_la_media()}**", "1. Sí. 23 + 6 + 5 + 4 = 38", f"3. Son {math.factorial(4) // 2}. Una manera", f"7. Solo {30 + 29}. La primera jugada")
peor13 = corre("13/optimista", ("min(x for", "max(x for")).strip(); vale("capítulo 13: la grieta", peor13 == "36 km, mirando 5" and "Mira solo 5 cosas, rapidísimo. Y dice 36 km" in T and "`max(x for`" in T)
vale("capítulo 13: el tres en raya acaba en empate, y todas las podas dan lo mismo", X.tres(False)[0] == 0 == X.tres(True)[0] and len({v["mejor"] for v in AR["maneras"].values()}) == 1 and all(len({X.recados(k, p, c)["mejor"] for _, p, c in X.MANERAS}) == 1 for s in range(40) for k in [X.mapa(5, s)]))
vale("capítulo 13: contra otro", [min(j["puntos"]) for j in RV] == [3, 2, 5] and RV[0]["puntos"][1] == 3 and "Con C te aseguras un 5. Si en A aparece un 3" in T and sum(1 for p in H.itertools.permutations(range(1, 5)) if p[0] < p[-1]) == 12 and KM[0][2] + KM[2][4] == 23 and (ent[1], ent[3], ent[0]) == (6, 5, 4))
# Capítulo 15: no calcularlo dos veces
T = lee("capitulos/15-memoria.md"); mn = X.maneras; AP = lambda n: X.pasos("15/apuntada", "maneras", n); CA = conf(T, "calles")[0]
vale("capítulo 15: los programas del texto", enseña("15/escalera", "maneras") and X.cod("15/apuntada").split("\n\nprint")[0] in T)
vale("capítulo 15: los pasos sin apuntar", all(X.pasos("15/escalera", "maneras", n) == X.ESCALERA(n) for n in (1, 2, 5, 10, 16)))
frases("capítulo 15", f"Con seis peldaños son {X.preguntas(6)} preguntas, y **solo hay {'siete' if 6 + 1 == 7 else '?'} distintas**", *[f"| {n} | {miles(X.ESCALERA(n))} pasos | {'**' * (n == 40)}{AP(n)} pasos{'**' * (n == 40)} |" for n in (10, 20, 30, 40)], f"La segunda sube {AP(20) - AP(10)}", f"necesitaba {miles(H.pasos_mejor(40, [1, 2, 5, 10]))} pasos", f"Con la libreta son **{X.pasos('15/monedas', 'mejor', 40)} pasos**", "solo hay 41 preguntas posibles", f"Hay {CA['filas'] * CA['columnas']} esquinas",
       f"1. {mn(4)}, {mn(5)} y {mn(6)}. Cada una", "2. Hay 13. Con 2 peldaños son 2, con 3 son 4, con 4 son 7, y 2 + 4 + 7 = 13", "3. 99: de la de 2 a la de 100", f"4. Hay {X.caminos(3, 3)[-1][-1]}. Y en la del dibujo, {X.caminos(5, 6)[-1][-1]}", f"6. Hay {X.doble_a_mano(6)}. Son {mn(6)} en total, y hay {'cuatro' if mn(6) - X.doble_a_mano(6) == 4 else '?'} con dos dobles seguidos")
vale("capítulo 15: crece más de cien veces cada diez peldaños", all(X.ESCALERA(n + 10) > 100 * X.ESCALERA(n) for n in (10, 20, 30)) and AP(30) - AP(20) == AP(40) - AP(30) == 70 and X.caminos(3, 3)[-1][-1] == 6)
e15 = {"sabe": {}}; exec(next(b for b in re.findall(r"```python\n(.*?)```", T, re.S) if "doble" in b), e15); mal15 = e15["maneras"](10, False); e15b = {"sabe": {}}; exec(next(b for b in re.findall(r"```python\n(.*?)```", T, re.S) if "doble" in b).replace("n not in sabe", "(n, doble) not in sabe").replace("sabe[n]", "sabe[n, doble]"), e15b)
vale("capítulo 15: la grieta", mal15 == 89 == mn(10) and e15b["maneras"](10, False) == 41 == X.doble_a_mano(10) and "dice **89**" in T and "buena es **41**" in T and all(X.doble_mal(n)[1] == X.doble_a_mano(n) for n in range(1, 11)))
def tres_(n): return 1 if n == 0 else 0 if n < 0 else sum(tres_(n - k) for k in (1, 2, 3))
p15 = X.programa("15/apuntada"); p15["maneras"](100); lim = X.programa("15/apuntada")
def para(f, n):
    try: f(n)
    except RecursionError: return True
    return False
vale("capítulo 15: soluciones", [tres_(n) for n in (2, 3, 4, 5)] == [2, 4, 7, 13] and sorted(p15["sabe"]) == list(range(2, 101)) and para(lim["maneras"], 3000) and not any(para(lim["maneras"], k) for k in range(500, 3001, 500)) and corre("15/monedas", ("[10, 5, 2, 1]", "[4, 3, 1]"), ("mejor(40)", "mejor(6)")).strip() == "2" and len(H.goloso(6, [1, 3, 4])) == 3)
# Capítulo 16: rellenar la tabla
T = lee("capitulos/16-tabla.md"); TM = js("datos/16/mochila.json"); CO = X.COSAS; sin = [c for c in CO if c[0] != "otro libro"]; e16 = X.programa("16/palabras"); dist = e16["cambios"]
def voraz(regla):
    k, v = 10, 0
    for c in sorted(CO, key=regla, reverse=True):
        if c[1] <= k: k -= c[1]; v += c[2]
    return v
vale("capítulo 16: los programas del texto", enseña("16/mochila", "mochila") and enseña("16/fila", "mochila") and TM["cosas"] == [list(c) for c in CO])
az16 = random.Random(16); vale("capítulo 16: la tabla acierta, con todas sus filas y con una", TM["tabla"][-1][-1] == X.grupos(CO, 10)[0] == 48 and all(X.una_fila(c, 20) == X.programa("16/mochila")["mochila"](c, 20)[-1][-1] == X.grupos(c, 20)[0] for c in [[(i, az16.randint(1, 12), az16.randint(1, 30)) for i in range(7)] for _ in range(40)]))
frases("capítulo 16", f"Son {voraz(lambda c: c[2])} €.", "pesan 10 kg justos y valen 48 €", "La última dice cuánto: 48 €", *[f"| {n} | {miles(2 ** n)} | {'**' * (n == 40)}{miles(n * 101)}{'**' * (n == 40)} |" for n in (10, 20, 40)], f"Sale {X.una_fila(sin, 10)}. Ahora quita `reversed`", f"Sale **{X.una_fila(sin, 10, False)}**. Ha metido", f"La tabla tenía {len(TM['tabla'][0])} columnas. Ahora tiene **{miles(10 ** 4 + 1)}**", f"los grupos, {2 ** len(CO)}", f"1. {TM['tabla'][-1][7]} €: un libro y el agua", f"Coge la cámara y el agua: {voraz(lambda c: c[2] / c[1])} €", f"{'Dos' if dist('examen', 'exmaen') == 2 else '?'}. Para quien teclea", f"{', '.join(str(H.cuantas(6, [1, 3, 4])[k]) for k in range(1, 6))} y {H.cuantas(6, [1, 3, 4])[6]}. Cada una", "ya son 16 casillas, las mismas que grupos", "Pesan 30 kg en total. Haz una mochila de 15 kg")
vale("capítulo 16: soluciones", X.grupos(CO, 7)[0] == 31 == 24 + 7 and 5 + 2 == 7 and 4 * 4 == 2 ** len(CO) and X.una_fila([(k, k, k) for k in (8, 7, 6, 5, 4)], 15) == 15 and dist("algoritmo", "logaritmo") == 3 and dist("vaca", "barca") == 2 and round(24 / 5, 2) == 4.8 and 30 / 6 == 5)
# Parte III: los datos de los enunciados son los mismos con los que salen las soluciones
yy = lambda l: ", ".join(map(str, l[:-1])) + f" y {l[-1]}"
T = lee("capitulos/10-partir.md"); frases("capítulo 10", f"los {mov(3)} de antes, el grande, y otra vez {mov(3)}", "una torre de 64 discos", f"si ya tuvieras 3{'⁰¹²³⁴⁵⁶'[13 // 2]}, bastaría con multiplicarlo por sí mismo, y por 3 una vez más", "| **1 · ", "| **2 · ", "| **3 · ", "Lo difícil es el paso 2", "Para multiplicar 47 por 86", "«1 de la mitad» por «2 de la mitad»", "para llegar a 1000, la de", "para calcular 3 elevado a 20?", "**El torneo.** 64 jugadores", "y hay que echar a 63", "el mayor de 8 números", "de una pasada también son 7.", "Multiplica 23 por 41", "Al llegar a 0, la mitad de 0 es 0", "tres veces los n − 1:", "siempre una potencia de 3, menos 1", "[en 1883]", "En 1960, Andréi", "Un estudiante de 23 años")
T = lee("capitulos/11-dedos.md"); a11, b11, c11 = PX[0], PX[-1], PX[-2]; frases("capítulo 11", "un vale de 28 €", f"Pero ese {a11 + b11} ya te ha dicho algo", f"| {a11} + {b11} se pasa, y el {a11} es el más barato | El de {b11} se pasa", f"| {a11} + {c11} se queda corto, y el {c11} es el más caro que queda | El de {a11} se queda corto", "Con el vale de 32 no hay", "ventanas de 30 días", "un viaje de 15 minutos", "Con mil canciones son 2000 movimientos, como mucho", "en orden: 8, 6, −5 y 1. ¿Cuántos seguidos caben en 10 €?", "Al meter el 6 se pasa de 10, y suelta el 8", "después venía un −5 que", f"La lista es {yy(L11)}. Busca dos que sumen 22", f"Con {yy(V11)}, ¿cuáles", "ordenadas: 2, 5, 8, 11, 14 y 1, 5, 6, 11, 15.", "caben en 10 minutos", "un vale de 24 € no hay", "más cerca de 24.", "más de n − 1 cuentas", "empiezan a n − 1 puestos", "que sumen 40.")
T = lee("capitulos/12-atras.md"); frases("capítulo 12", "dudas entre el 1 y el 7. Pones el 1,", "poner cuatro reinas en un tablero de 4 por 4 sin", "En un tablero de verdad, de 8 por 8,", "Con ocho reinas salen 92.", "en un tablero de 2 por 2? ¿Y con tres en uno de 3 por 3?", "monedas de 8, 6, 5, 4 y 3, una de cada. ¿De cuántas maneras pagas 15?", "en un tablero de 4 por 4, una en cada fila", "encontrarías las 92", "con `N = 2` y con `N = 3`", "tiene 8 columnas, la segunda 7, la tercera 6: 8·7·6·5·4·3·2·1.")
T = lee("capitulos/13-podar.md"); D13 = {k: re.search(rf"^{k}\. (.*)", T.split("## Ejercicios")[1], re.M)[1] for k in (1, 3, 6, 7)}; r13 = AR["maneras"]["todo"]["mejor"]
frases("capítulo 13", "los 24 recorridos enteros", f"y el mejor tiene {r13}. Parece", "Pero quedan el 3, el 4 y volver. Al 3 se llega", "Hemos inventado 1000 mapas", f"Y dice 36 km, cuando hay uno de {r13}", f"Llevas casa → 2 → 4, que son {KM[0][2] + KM[2][4]} km, y el mejor tiene 36. Lo mínimo para llegar a cada sitio es {ent[1]} al 1, {ent[3]} al 3 y {ent[0]} a casa", "Ya no baja de 36", "Casa → 1 → 2 → 3 → 4 → casa mide", "llegar allí cuenta −8 km", "dijera siempre 0,", "te asegura un 4. En la B, la primera respuesta que miras te deja en 4.", "En B te llevas 4 o menos", "el mejor empieza valiendo 999", "Tienes 30 jugadas, y tu rival 30 respuestas a cada una. Son 900", "mirarla entera: 30. De las otras 29")
vale("capítulo 13: el mejor empieza en 999", "mejor = 999" in X.cod("13/poda"))
T = lee("capitulos/15-memoria.md"); sube = lambda n: [[1] * n] if n < 2 else [s + [1] for s in sube(n - 1)] + [s + [2] for s in sube(n - 2)]; dd = [s for s in sube(6) if any(a == b == 2 for a, b in zip(s, s[1:]))]; sig = lambda s: "+".join(map(str, s))
vale("capítulo 15: las maneras escritas", sorted(re.findall(r"[12](?:\+[12])+", T.split("son tres:")[1].split(". Con diez")[0])) == sorted(map(sig, sube(3))) and sorted(re.findall(r"[12](?:\+[12])+", T.split("dobles seguidos: ")[1].split("\n")[0])) == sorted(map(sig, dd)) and len(sube(3)) == mn(3) == 3)
frases("capítulo 15", "las maneras de subir 9 y las de subir 8,", *[f"| ¿Maneras de subir {n}? | Las de {n - 1} más las de {n - 2} |" for n in (10, 9, 8)], "fíjate en el 8: **lo preguntan dos**. Y el 7, y el 6.", "Para subir 5 peldaños, ¿cuántas veces se preguntará por el 2?", "distintas**: del 0 al 6.", "y para dar 40 necesitaba", "el mejor cambio de 12?", "posibles: de 0 a 40", "con las de 1, 3 y 4, donde", "«6 peldaños: tantas»", "se suben 4 peldaños? ¿Y 5? ¿Y 6?", "hay con 5 peldaños?", "Para subir 100 peldaños", "cuadrícula de 3 por 3 esquinas", "Las de 0 y 1 salen solas", "Como mucho 2n: cada", "la de 3000 pregunta por la de 2999, y esa por la de 2998", "en orden: la 500, la 1000, la 1500…")
T = lee("capitulos/16-tabla.md"); (_, pc, vc), (_, pl, vl), (_, pl2, vl2), (_, pa, va) = CO; caj = [8, 7, 6, 5, 4]
frases("capítulo 16", "Es la mochila del [capítulo 14](14-goloso.md)", f"Caben 10 kg. Hay una cámara de {pc} kg que vale {vc} €, dos libros de {pl} kg que valen {vl} € cada uno, y una botella de agua de {pa} kg que vale {va} €.", f"Le quedan {10 - pc} kg, y mete", "| Cosas, en 100 kg |", "Richard Bellman hacia 1950", f"cuando llega a los 10 kg, la casilla de los {10 - pl} kg ya", "del capítulo 15 ya eran", f"La cámara no pesa {pc} kg, pesa 6043 gramos. Y en la mochila caben {miles(10 ** 4)}.", "Si solo caben 7 kg", "Con monedas de 1, 3 y 4, rellena una fila con las mínimas que hacen falta para dar 1, 2, 3, 4, 5 y 6.", "sabes que te llevas 48 €", f"del [capítulo 3](03-todo.md) pesan {yy(caj)} kg", f"La cámara sale a {vc // pc} € por kilo, y los libros, a {vl / pl:.2f} €.".replace(f"{vl / pl:.2f}", f"{vl / pl:.2f}".replace(".", ",")), "Cada una es 1 más", "Hasta 4. Con cuatro filas", "Lo más que cabe son 15, así que el reparto perfecto existe: 15 y 15")
vale("capítulo 16: las cajas son las del capítulo 3, y los libros pesan y valen igual", (pl, vl) == (pl2, vl2) and sum(caj) == 30 and all(str(k) in lee("capitulos/03-todo.md") for k in caj))
# Las fórmulas de cuatro visualizadores, ejecutadas con Node y comparadas con las de Python
import subprocess
NODO = """import {filas} from './widgets/trozos.mjs'; import {tabla} from './widgets/palabras.mjs'; import {cuenta} from './widgets/calles.mjs'; import {arbol} from './widgets/escalera.mjs';
const A = JSON.parse(process.argv[1]), ult = T => T[T.length - 1][T[T.length - 1].length - 1];
console.log(JSON.stringify([A.trozos.map(([n, k, m]) => filas(n, k, m).map(x => x[0])), A.pal.map(([a, b]) => ult(tabla([...a], [...b]))), A.calles.map(([f, c, o]) => cuenta(f, c, new Set(o.map(([i, j]) => i * c + j)))), A.sube.map(([n, s]) => arbol(n, s).N.length)]))"""
pide = {"trozos": [[n, f["trozos"], bool(f.get("menos"))] for n in TZ["tallas"] for f in TZ["formas"]], "pal": [["vaca", "barca"], ["murciélago", "mucielago"], ["examen", "exmaen"], ["algoritmo", "logaritmo"], ["", "abc"], ["casa", "casa"]], "calles": [[CA["filas"], CA["columnas"], CA["obras"]], [5, 6, []], [3, 3, []]], "sube": [[n, s] for n in (4, 5, 6) for s in (0, 1)]}
sale = json.loads(subprocess.run(["node", "--input-type=module", "-e", NODO, json.dumps(pide)], cwd=RAIZ, capture_output=True, text=True).stdout or "[0,0,0,0]")
vale("parte III: los visualizadores cuentan lo mismo que Python", sale == [[X.trozos(*a) for a in pide["trozos"]], [dist(a, b) for a, b in pide["pal"]], [[v for f in X.caminos(a, b, [tuple(o) for o in c]) for v in f] for a, b, c in pide["calles"]], [X.preguntas(n) if not s else 2 * n - 1 for n, s in pide["sube"]]])
vale("parte III: el visualizador de los dedos tacha lo que dice el texto", "N * (N - 1) / 2 - (j - i) * (j - i + 1) / 2" in lee("widgets/dedos.mjs") and "(D - 1) * (v + 1)" in lee("widgets/ventana.mjs"))
t02, t15 = (js(f"datos/{c}/taller.json") for c in ("02", "15")); fuera = t15["monedas"]["visto"]["pasos"] - X.pasos("15/monedas", "mejor", 40)
vale("el taller cuenta las líneas de fuera, y se dice", f"(El taller dirá {t15['monedas']['visto']['pasos']}, porque cuenta también las cuatro líneas de fuera" in lee("capitulos/15-memoria.md") and fuera == 4 and f"la tabla dice {miles(100 ** 2 + 100 + 2)} y el taller dice {miles(t02['parejas']['visto']['pasos'])}." in lee("capitulos/02-pasos.md"))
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

# Parte IV: dónde guardar las cosas
import collections, functools, heapq, subprocess; import datos4 as Y
for f, h in Y.DATOS.items(): vale(f"{f} es lo que sale hoy", js(f) == json.loads(json.dumps(h())))
def esta(f, *cuales):      # el capítulo enseña esas funciones del programa tal cual
    c = Y.cod(f); return all((m := re.search(rf"^def {x}\(.*?(?=\n\n(?! )|\Z)", c, re.S | re.M)) and m[0] in T for x in cuales)
LET = dict(zip(range(13), "cero uno dos tres cuatro cinco seis siete ocho nueve diez once doce".split())); es1 = lambda x, k=1: f"{x:.{k}f}".replace(".", ",").replace(",0", "") if k else str(round(x))
def sol(k): return re.search(rf"^{k}\. (.*(?:\n(?!\d+\. |::::|$).*)*)", T.split("## Solucionario")[1], re.M)[1]
enun = lambda k: re.search(rf"^{k}\. (.*(?:\n(?!\d+\. |::::|$).*)*)", T.split("## Ejercicios")[1].split("## Solucionario")[0], re.M)[1]
# Capítulo 17: el último, o el primero
T = lee("capitulos/17-pila.md"); W = {w: conf(T, w)[0] for w in ("deshacer", "cierra", "turnos", "calor")}; bien = Y.programa("17/cierra")["bien"]; TU = W["turnos"]; cola17, pila17 = (Y.turnos(TU["llegan"], TU["dura"], u) for u in (False, True)); ESP = [max(x[2] for x in t) for t in (cola17, pila17)]
vale("capítulo 17: los programas del texto", esta("17/cierra", "bien") and esta("17/calor", "espera") and Y.cod("17/cierra").split("\n")[0] in T)
def por_dentro(t):      # otra manera de saber si está bien cerrado: quitar parejas hasta que no queden
    t = re.sub(r"[^()\[\]{}]", "", t)
    while (u := re.sub(r"\(\)|\[\]|\{\}", "", t)) != t: t = u
    return not t
vale("capítulo 17: los paréntesis", all(bien("".join(x)) == por_dentro("".join(x)) for n in range(7) for x in H.itertools.product("()[]", repeat=n)) and bien("f(x[2])") and not bien("([)]") and "`f(x[2])`" in T and "`([)]`" in T and [x["texto"] for x in js("datos/17/cierra.json")] == Y.TEXTOS)
vale("capítulo 17: los turnos", [sum(x[2] for x in t) / len(t) for t in (cola17, pila17)] == [5, 5] and TU["nombres"][max(pila17, key=lambda x: x[2])[0]] == "Luis" and TU["llegan"] == list(range(len(TU["nombres"]))) and TU["dura"] == 3 and len(TU["nombres"]) == 6)
CA, CL, ABA = Y.calor(Y.GRADOS)["pasos"][-1]["van"], Y.calor_lento(Y.GRADOS), list(range(1000, 0, -1)); palabras = W["deshacer"]["palabras"]
frases("capítulo 17", "llega alguien cada minuto, y atender a cada uno son tres", "De media esperan lo mismo: 5 minutos", f"quien más espera está {ESP[0]} minutos. Con la pila, **{ESP[1]}, y es quien había llegado el segundo**", f"Con mil días que van refrescando son {miles(Y.calor_lento(ABA))} comparaciones", f"{LET[CA].capitalize()} comparaciones, y mirando hacia delante eran {'quince' if CL == 15 else '?'}. Con aquellos mil días, **{Y.calor(ABA)['pasos'][-1]['van']}**", f"Vaciar así una cola de {miles(10 ** 5)} cosas son **{miles(sum(range(10 ** 5)))} mudanzas**", "Las mismas seis personas" if len(TU["nombres"]) == 6 else "?", "Escribes cuatro palabras, deshaces dos y escribes otra")
vale("capítulo 17: deshacer", len(palabras) >= 5 and len(set(palabras)) == len(palabras))
def saca17(pila):
    d, s = collections.deque(), []; q = lambda: s.append(d.pop() if pila else d.popleft())
    for x in (1, 2, 3): d.append(x)
    q(); d.append(4); q(); q(); return s
ORD = Y.salidas(3); DP = Y.dos_pilas([1, 2, 3, None, 4, None, None, None])
frases("capítulo 17", f"1. Con una pila, {'{}, {} y {}'.format(*saca17(True))}. Con una cola, {'{}, {} y {}'.format(*saca17(False))}", "2. Pila, cola y pila", "5. En el orden 3, 1, 2. Si", f"Los otros {LET[len(ORD)]} órdenes sí", "6. Llega a haber 100. Con las parejas seguidas, nunca más de 1", "así que son cuatro movimientos como mucho")
vale("capítulo 17: soluciones", set(H.itertools.permutations((1, 2, 3))) - ORD == {(3, 1, 2)} and sol(3).startswith("`False`") and not bien("a)(b") and bien("hola") and "`a)(b`" in enun(3) and "Sin paréntesis, `True`" in sol(3) and max(len(p["pila"]) for p in Y.cierra("(" * 100 + ")" * 100)["pasos"]) == 100 and max(len(p["pila"]) for p in Y.cierra("()" * 100)["pasos"]) == 1 and DP == ([1, 2, 3, 4], 16) and "1, 2 y 3. Sacas uno, metes el 4 y sacas dos más" in enun(1))
az17 = random.Random(17); vale("capítulo 17: el calor", all(Y.calor(g)["pasos"][-1]["faltan"] == [next((j - i for j in range(i + 1, len(g)) if g[j] > g[i]), 0) for i in range(len(g))] and Y.calor(g)["pasos"][-1]["van"] <= 2 * len(g) - 3 for g in [[az17.randint(5, 35) for _ in range(az17.randint(3, 40))] for _ in range(200)]) and W["calor"]["archivo"] == "datos/17/calor.json" and "nunca más de 2n" in T.replace("no hace nunca más de 2n", "nunca más de 2n"))
vale("capítulo 17: los talleres", [x["ejemplos"] for x in conf(T, "taller")] == [["cierra", "cola"], ["calor"]] and [l.split()[1] for l in corre("17/cola").split("\n") if l] == ["Ana", "Luis", "Marta", "Pau"] and "pasa Marta" in corre("17/cola", ("print(\"pasa\", cola.popleft())\ncola.append", "print(\"pasa\", cola.pop())\ncola.append")).split("\n")[0] and "un 0 quiere decir" in T.lower())
frases("capítulo 17, enunciados", "En una pila entran 1, 2 y 3, en ese orden, y puedes sacar cuando quieras", "Cien paréntesis que abren, y después cien que cierran", "no hace nunca más de 2n comparaciones", "Si el 3 sale el primero, es que los otros dos siguen dentro, y el 2 está encima del 1")
# Capítulo 18: ir directo
T = lee("capitulos/18-cajones.md"); W = {w: conf(T, w)[0] for w in ("cajon", "llena")}; PAL = W["cajon"]["palabras"]; suma = [Y.cajon(p, 10) for p in PAL]; por37 = [Y.cajon(p, 10, "por37") for p in PAL]; letras = lambda p: [Y.letra(c) for c in p]; LL = {(n, d): Y.llena(n, d) for n in (512, 1000) for d in (False, True)}; MILLON = Y.llena(10 ** 6, True); mit = lambda n: n.bit_length()
def choca18(n, veces=20000, az=random.Random(365)): return sum(len({az.randrange(365) for _ in range(n)}) < n for _ in range(veces)) / veces
vale("capítulo 18: los programas del texto", esta("18/cajones", "guarda", "busca") and esta("18/pareja", "pareja"))
vale("capítulo 18: la cuenta del dibujo", "".join(re.findall(r"([a-z]) \d+", T.split("| **1 ·**")[1].split("\n")[0])) == "saco" and f"s {letras('s')[0]} + a {letras('a')[0]} + c {letras('c')[0]} + o {letras('o')[0]} = {sum(letras('saco'))}" in T and f"La última cifra: el {Y.cajon('saco', 10)}" in T and len({"".join(sorted(p)) for p in PAL}) == 1 and set(suma) == {8})
frases("capítulo 18", f"Salen el {por37[0]}, el {por37[1]}, el {por37[2]}, el {por37[3]} y otra vez el {por37[4]}", f"son {'diez' if mit(1000) == 10 else '?'} preguntas, y antes hay que ordenarlos", f"Con 23 personas ya pasa más de la mitad de las veces: el {es1(100 * Y.choque(23))} %. Con 57, el {es1(100 * Y.choque(57))} %. Y hay 365 cajones", f"Con 512 en ocho cajones hay que mirar {es1(LL[512, False]['media'])} de media. Si los cajones se doblan cuando hace falta, {es1(LL[512, True]['media'])}.", f"| 1000 | 1000 | {mit(1000)} | **{LL[1000, True]['peor']}** |", f"| {miles(10 ** 6)} | {miles(10 ** 6)} | {mit(10 ** 6)} | **{MILLON['peor']}** |", f"solo pasa de {LET[LL[1000, True]['peor']]} a {LET[MILLON['peor']]}", "Hay mil veces más nombres", f"Probar todas las parejas son {miles(tod(1000))}", f"| Añadir ocho cajones | {miles(sum(range(8, 1000, 8)))} |", f"| Doblar | **{Y.mudanzas(1000)}** |", "las mudanzas son 8 + 16 + 32 + … + 512")
vale("capítulo 18: los cumpleaños", Y.choque(22) < .5 < Y.choque(23) and all(abs(choca18(n) - Y.choque(n)) < .02 for n in (23, 30, 57)) and sum(8 * 2 ** j for j in range(7)) == Y.mudanzas(1000) == 1016 < 2 * 512 and all(8 * 2 ** k == sum(8 * 2 ** j for j in range(k)) + 8 for k in range(1, 7)))
vale("capítulo 18: los nombres del visualizador", W["llena"]["tallas"][-1] == 512 and len(set(Y.nombres(2000))) == 2000 and LL[1000, True]["cajones"] == 1024 and MILLON["cajones"] == 2 ** 20 and sum(MILLON["reparto"]) == 10 ** 6)
CJ = Y.programa("18/cajones"); az18 = random.Random(18); DIC = {}
for _ in range(600): k, v = az18.choice(Y.nombres(200)), az18.randrange(100); CJ["guarda"](k, v); DIC[k] = v
vale("capítulo 18: el diccionario a mano hace lo mismo que el de Python", all(CJ["busca"](k) == DIC.get(k) for k in Y.nombres(260)) and sum(map(len, CJ["cajones"])) == len(DIC) and corre("18/cajones").startswith("9 None") and "ocho" in T and "range(8)" in Y.cod("18/cajones") and corre("18/cajones", ("range(8)", "range(2)")).startswith("9 None"))
vale("capítulo 18: el vale", all(bool(Y.programa("18/pareja")["pareja"](l, v)) == bool(par11(l, v)) for s in range(40) for l in [random.Random(s).sample(range(1, 40), 9)] for v in range(5, 70, 3)) and sorted(eval(Y.cod("18/pareja").split("print(pareja(")[1].split(", 28")[0])) == PX and "vale de 28 €" in T and corre("18/pareja").strip() == "(11, 17)")
vale("capítulo 18: la grieta", corre("18/perdida").split("\n")[:3] == ["Ana: True", "Ana: False", "Eva: False"] and corre("18/perdida", ('ficha["nombre"] = "Eva"', 'cajones[cajon("Ana")].remove(ficha)\nficha["nombre"] = "Eva"\ncajones[cajon("Eva")].append(ficha)')).split("\n")[:3] == ["Ana: True", "Ana: False", "Eva: True"] and corre("18/cuenta").strip().endswith("el"))
try: {[1]: 2}; lista = False
except TypeError: lista = True
E1 = ["sol", "los", "luna"]; vale("capítulo 18: soluciones", lista and "da `TypeError`" in T and all(f"«{p}»" in enun(1) for p in E1) and {tuple(sorted(p)) for p in PAL} == {tuple("acos")} and "dan `acos`" in sol(4) and all(f"«{p}»" in sol(4) for p in PAL) and all(Y.cajon(p, 10) == functools.reduce(lambda s, c: s * 31 + Y.letra(c), p, 0) % 10 for p in PAL + E1) and not (100 <= 8 * 12) and 100 - 8 * 12 == 4 and -(-100 // 8) == 13 and sol(6).startswith("La b y la c"))
frases("capítulo 18", "1. Al {}, al {} y al {}. Las sumas son {}, {} y {}".format(*[Y.cajon(p, 10) for p in E1], *[sum(letras(p)) for p in E1]), f"Probando todas las parejas son {miles(tod(1000))}", "3. Mil, una por número", f"5. Tiene {-(-100 // 8)}. Con 12 en cada uno caben 96, y sobran 4", f"7. El {es1(100 * Y.choque(30))} %. Es 1 menos", f"hasta {365 - 29}/365", "Un número y 31 veces ese número acaban en la misma cifra")
frases("capítulo 18, enunciados", "La a vale 1, la b vale 2, y la z, 26", "Hay 100 nombres en 8 cajones", "Hay 30 alumnos", "multiplica por 31 en vez de por 37", "Multiplicar por 37 antes de sumar cada letra", "365/365 · 364/365 · 363/365… y así")
# Capítulo 19: siempre el más urgente
T = lee("capitulos/19-monton.md"); W = {w: conf(T, w)[0] for w in ("monton", "podio", "adivina")}; PO = js("datos/19/podio.json"); az19 = random.Random(19); filas = lambda n: n.bit_length(); ent10 = lambda n: Y.entran(n, 10)
vale("capítulo 19: los programas del texto", esta("19/monton", "mete", "saca") and Y.es_monton(W["monton"]["monton"]) and len(set(W["monton"]["monton"] + W["monton"]["entran"])) == 10 and eval(corre("19/monton").split("\n")[0]) == W["monton"]["monton"])
vale("capítulo 19: el montón ordena, y no compara más de lo que dice la tabla", all(Y.ordena(l) == sorted(l) for l in [[az19.randrange(50) for _ in range(az19.randint(1, 60))] for _ in range(200)]) and eval(corre("19/monton").split("\n")[1]) == [1, 3, 4, 7, 8, 9])
def cuesta(n):      # meter el que hace n y sacar uno de n, en montones al azar y en el peor de los casos
    m = Y.uno_a_uno(az19.sample(range(1, 10 ** 7), n - 1)); a = Y.compara(Y.MO["mete"], m, Y.N(0))[0]; assert Y.es_monton(m)
    return a, max(Y.compara(Y.MO["saca"], Y.uno_a_uno(az19.sample(range(1, 10 ** 7), n)))[0] for _ in range(5))
c19 = cuesta(1000); vale("capítulo 19: lo que cuesta", c19[0] == Y.sube_max(1000) and c19[1] <= Y.baja_max(1000) and Y.compara(Y.MO["saca"], Y.uno_a_uno(range(1000)))[0] in range(15, 19))
GO = [Y.compara(Y.de_golpe, l)[0] for l in [list(range(1000, 0, -1)), list(range(1000))] + [az19.sample(range(10 ** 6), 1000) for _ in range(20)]]; alturas = sum(filas(1000 // i) - 1 if 1000 // i else 0 for i in range(1, 1001))
def alto(i, n):      # cuántas filas tiene por debajo el puesto i de un montón de n
    h = 0
    while 2 * i + 1 < n: i = 2 * i + 1; h += 1
    return h
ALT = [alto(i, 1000) for i in range(1000)]; vale("capítulo 19: de golpe", 2 * sum(ALT) < 2000 and max(GO) <= 2 * sum(ALT) and Y.compara(Y.uno_a_uno, range(1000, 0, -1))[0] == sum(map(Y.sube_max, range(1, 1001))) and ALT.count(0) == 500 and ALT.count(1) == 250 and 120 <= ALT.count(2) <= 125 and ALT.count(max(ALT)) == 1 and all(Y.es_monton(Y.de_golpe(az19.sample(range(99), n))) for n in range(1, 60)))
frases("capítulo 19", f"Con mil tareas hay {LET[filas(1000)]} filas. Con un millón, {'veinte' if filas(10 ** 6) == 20 else '?'}", f"| 1000 | 999 | {Y.sube_max(1000)} | {Y.baja_max(1000)} |", f"| {miles(10 ** 6)} | {miles(10 ** 6 - 1)} | {Y.sube_max(10 ** 6)} | **{Y.baja_max(10 ** 6)}** |", f"Ordenarlas todas son [más de {V.minimo_grande(10 ** 6) // 10 ** 6} millones](09-limite.md)", f"en el peor de los casos, son {sum(map(Y.sube_max, range(1, 1001)))} comparaciones", "Son menos de 2000, pase lo que pase", f"Lo normal son unas {round(ent10(10 ** 4))}", f"Aquí se guardan {LET[PO['k']]}", "Debajo del puesto `i` están el `2i + 1` y el `2i + 2`. Encima, el `(i - 1) // 2`", "y no 18" if V.minimo_grande(10 ** 6) // 10 ** 6 == 18 else "?")
AD = W["adivina"]; vale("capítulo 19: los diez mejores", AD["opciones"][AD["acierto"]] == "Unas 125" and round(ent10(10 ** 6)) == 125 == AD["barras"][1]["n"] and AD["barras"][1]["texto"] == "125" and AD["barras"][0]["n"] == AD["maximo"] == 10 ** 6 and 10 / 1000 == 1 / 100 and 10 / 10 ** 6 == 1 / 10 ** 5 and "entre todas son unas 125" in AD["nota"] and "una vez de cada cien" in AD["nota"] and "una de cada cien mil" in AD["nota"] and PO["pasos"][-1]["mejores"] == sorted(PO["numeros"])[-3:] and corre("19/diez").strip() == "han entrado 90" and "10_000" in Y.cod("19/diez"))
def media10(n, veces):      # cuántas entran de verdad en las diez mejores, probando
    t = 0
    for _ in range(veces):
        m = []
        for i in range(n):
            x = az19.random()
            if len(m) < 10: heapq.heappush(m, x); t += 1
            elif x > m[0]: heapq.heapreplace(m, x); t += 1
    return t / veces
vale("capítulo 19: cuántas entran, probando", abs(media10(1000, 400) - ent10(1000)) < 1.5)
vale("capítulo 19: la grieta", corre("19/cambia").split() == ["1", "1", "1"] and corre("19/cambia", ("tareas[3] = 0", "heapq.heappush(tareas, 0)")).split() == ["1", "0", "0"] and "la de 1 día" in T and "tareas = [1, 4, 3, 9, 5]" in Y.cod("19/cambia") and "cambias el 9 por un 0" in T)
def mete19(l): m = []; [Y.MO["mete"](m, x) for x in l]; return m
M2 = [eval(x) for x in re.findall(r"`(\[[\d, ]+\])`", enun(2))]; TODOS = [(1,) + p for p in H.itertools.permutations(range(2, 8)) if Y.es_monton((1,) + p)]
hojas = {m.index(15) for m in [mete19(az19.sample(range(1, 16), 15)) for _ in range(400)]}
frases("capítulo 19", f"1. `{mete19([5, 3, 8, 1])}`", f"2. El primero sí. El segundo no: debajo del {M2[1][2]} hay un {M2[1][5]}", f"4. En {len(hojas)}, los de la fila de abajo", "5. Una. Se compara", f"7. Unas {round(ent10(1000))}. Las diez primeras", "6. La primera de cada lista")
vale("capítulo 19: soluciones", [Y.es_monton(m) for m in M2] == [True, False] and (M2[1][2], M2[1][5]) == (5, 4) and hojas == set(range(7, 15)) and {m.index(2) for m in TODOS} == {1, 2} and {m.index(3) for m in TODOS} == {1, 2, 3, 4, 5, 6} and all(m.index(3) in (3 - m.index(2), 2 * m.index(2) + 1, 2 * m.index(2) + 2) for m in TODOS) and Y.compara(Y.MO["mete"], [Y.N(4)] * 1000, Y.N(4))[0] == 1 and "entran 5, 3, 8 y 1, en ese orden" in enun(1) and "Hay 15 tareas distintas" in enun(4) and "Llegan mil notas" in enun(7))
def enmedio(l):      # dos montones: la mitad pequeña, con el mayor arriba, y la grande, con el menor
    a, b, s = [], [], []
    for x in l:
        heapq.heappush(a, -x); heapq.heappush(b, -heapq.heappop(a))
        if len(b) > len(a): heapq.heappush(a, -heapq.heappop(b))
        s.append(-a[0])
    return s
vale("capítulo 19: el de en medio y las cien listas", all(enmedio(l) == [sorted(l[:i])[(i - 1) // 2] for i in range(1, len(l) + 1)] for l in [[az19.randrange(99) for _ in range(30)] for _ in range(50)]) and list(heapq.merge(*[sorted(az19.sample(range(999), 5)) for _ in range(100)])) is not None)
frases("capítulo 19, enunciados", "El 3 sube por encima del 5. El 8 se queda. El 1 sube dos veces", "10 + 10/11 + 10/12 + … + 10/1000", "la que era para dentro de 9 días es para hoy", "El 0 está abajo", "Tienes cien listas ordenadas")
# Parte IV: las cuentas que hace la propia página son las mismas
NODO4 = """const [t, c, l, m] = JSON.parse(process.argv[1]); const A = await import("./widgets/turnos.mjs"), B = await import("./widgets/cajon.mjs"), C = await import("./widgets/cumple.mjs"), D = await import("./widgets/llena.mjs"), E = await import("./widgets/monton.mjs");
const fin = s => { let k = 0; while (s.modo && k++ < 99) s = E.paso(s); return [s.m, s.c]; };
console.log(JSON.stringify([t.map(x => [0, 1].map(u => A.atiende(x[0], x[1], u))), c.map(p => ["suma", "por"].map(r => B.numero(B.limpia(p), r))), [5, 23, 57].map(C.choque), [C.fecha(0), C.fecha(58), C.fecha(59), C.fecha(364)], l.map(n => [0, 1].map(d => { const r = D.reparte(n, d); return [r.cajones, r.media, r.peor, r.reparto]; })), D.nombres(20), m.map(x => [fin(E.entra(x[0], x[1])), fin(E.sale(x[0]))])]))"""
tt = [[TU["llegan"], TU["dura"]], [[0, 0, 1, 9, 9, 10], 2]]; mm = [[[int(x) for x in Y.uno_a_uno([az19.randrange(r) for _ in range(k)])], az19.randrange(r)] for k in range(1, 12) for r in (40, 6, 12)]; ll4 = [8, 32, 128, 512]
s4 = subprocess.run(["node", "--input-type=module", "-e", NODO4, json.dumps([tt, PAL + ["Ñandú"], ll4, mm])], cwd=RAIZ, capture_output=True, text=True); s4 = json.loads(s4.stdout or "null")
def una19(m, x):
    a = [Y.N(v) for v in m]; c1, _ = Y.compara(Y.MO["mete"], a, Y.N(x)); b = [Y.N(v) for v in m]; c2, _ = Y.compara(Y.MO["saca"], b); return [[list(map(int, a)), c1], [list(map(int, b)), c2]]
vale("parte IV: los visualizadores hacen la misma cuenta que Python", s4 and s4[0] == [[Y.turnos(*x, u) for u in (False, True)] for x in tt] and s4[1] == [[sum(letras(p)), functools.reduce(lambda s, c: s * 37 + Y.letra(c), p, 0)] for p in PAL + ["nandu"]] and all(abs(a - Y.choque(n)) < 1e-9 for a, n in zip(s4[2], (5, 23, 57))) and s4[3] == ["1 de enero", "28 de febrero", "1 de marzo", "31 de diciembre"] and all(a[:3] == [r["cajones"], r["media"], r["peor"]] and a[3] == r["reparto"] for x, n in zip(s4[4], ll4) for a, r in zip(x, (Y.llena(n, False), Y.llena(n, True)))) and s4[5] == Y.nombres(20) and [[x[0][0], x[1][0]] for x in s4[6]] == [[una19(*x)[0][0], una19(*x)[1][0]] for x in mm])
vale("parte IV: los visualizadores cuentan las mismas comparaciones", s4 and [[x[0][1], x[1][1]] for x in s4[6]] == [[una19(*x)[0][1], una19(*x)[1][1]] for x in mm])
# Parte V: caminos y conexiones
import datos5 as Z5
for f, h in Z5.DATOS.items(): vale(f"{f} es lo que sale hoy", js(f) == json.loads(json.dumps(h())))
def esta5(f, *cuales):      # el capítulo enseña esas funciones del programa tal cual, enteras
    B = re.split(r"\n\n(?=\S)", Z5.cod(f)); return all(any(b.startswith(f"def {c}(") and b in T for b in B) for c in cuales)
PAL5 = dict(LET) | {13: "trece", 15: "quince", 16: "dieciséis", 20: "veinte"}; pal = lambda n: PAL5.get(n, str(n)); baja = lambda l: [x.lower() for x in l]; junta5 = lambda l: ", ".join(l[:-1]) + (" e " if l[-1][0] in "iI" else " y ") + l[-1]
# Capítulo 20: dibujar el problema
T = lee("capitulos/20-dibujar.md"); LZ = conf(T, "lapiz"); FI = LZ[0]["figuras"]; CASA, PUEN = (Z5.corre("20/lineas")[0][k] for k in ("casa", "puentes")); imp = Z5.programa("20/lineas")["impares"]; TRI = LZ[1]["figuras"][0]
def pieza(L):      # ¿se puede llegar de cualquier punto a cualquier otro?
    M = collections.defaultdict(set); [(M[a].add(b), M[b].add(a)) for a, b in L]; return len(Z5.olas(lambda x: M[x], L[0][0])) == len(M)
def sale20(L): return any(Z5.trazos(L, p) for p in set("".join(L)))
az20 = random.Random(20); ALA = [["".join(az20.sample("ABCDE", 2)) for _ in range(az20.randint(2, 7))] for _ in range(300)]
vale("capítulo 20: la regla de los impares acierta siempre", all(sale20(L) == (len(imp(L)) <= 2 and pieza(L)) for L in ALA) and all(len(imp(L)) % 2 == 0 for L in ALA) and all(all(bool(Z5.trazos(L, p)) == (p in imp(L) if imp(L) else True) for p in set("".join(L))) for L in ALA if sale20(L)))
vale("capítulo 20: las figuras", [f["lineas"] for f in FI] == [CASA, ["AB", "BC", "CD", "DA", "AC", "BD"], PUEN] and [len(imp(f["lineas"])) for f in FI] == [2, 4, 4] and [sale20(f["lineas"]) for f in FI] == [True, False, False] and all(set("".join(f["lineas"])) == set(f["puntos"]) for f in FI + [TRI]) and imp(CASA) == ["A", "B"] and all(FI[0]["puntos"][x][1] > 80 for x in "AB") and FI[0]["puntos"]["E"][1] < 20)
vale("capítulo 20: la grieta", imp(TRI["lineas"]) == [] and not pieza(TRI["lineas"]) and not sale20(TRI["lineas"]) and "Dos triángulos" in T)
GR = sorted(collections.Counter("".join(PUEN)).values(), reverse=True); D20, L20 = Z5.rio(); vale("capítulo 20: el río", len(D20) == len(L20) == 10 == sum(c == b or (c != l and c != k) for b, l, c, k in H.itertools.product((0, 1), repeat=4)) and max(D20.values()) == D20[1, 1, 1, 1] == 7)
frases("capítulo 20", "En la casa son dos: las esquinas de abajo. Empezando en una de ellas hay {} maneras. Empezando en el tejado, ninguna".format(Z5.trazos(CASA, "A")), f"Son {junta5(list(map(str, GR)))}: cuatro impares. No se puede", "en cuatro trozos, con siete puentes", f"Hay {2 ** 4} situaciones, y solo {len(D20)} están permitidas", "Con mil sitios y cinco calles en cada uno, son un millón de casillas", f"En el diccionario, {1000 * 5} nombres", "De todos los puntos salen dos líneas", "El mapa del lobo tiene diez puntos", "Son doce calles" if len(Z5.corre("20/vecinos")[0]["calles"]) == 12 else "?",
       "3. Salen 45. Cada una da 9, que son 90", "1. La S y la O. La E y la A tienen cuatro puntos impares, y la H, seis", "Quedan dos", "De cada número salen 8: seis a los demás, y dos de su doble", "Sin los seises son 7, todos impares, y son seis números", "En una fiesta de 10 personas", "las 28 fichas del dominó", "[en 1735](https://scholarlycommons", "una jarra de 3 litros y otra de 5, sin marcas", "todas las que llevan un 6", "los números, del 0 al 6, y cada")
LETRAS = dict(E=["ab", "bc", "ad", "be", "cf"], A=["ab", "bc", "cd", "de", "bd"], H=["ab", "bc", "de", "ef", "be"]); DOM = lambda n: [(str(a), str(b)) for a in range(n + 1) for b in range(a, n + 1)]
vale("capítulo 20: soluciones", [len(imp(LETRAS[k])) for k in "EAH"] == [4, 4, 6] and len(DOM(6)) == 28 and imp(DOM(6)) == [] and len(imp(DOM(5))) == 6 and all(len(imp(PUEN + [a + b])) == 2 for a, b in H.itertools.combinations("ABCD", 2)) and math.comb(10, 2) == 45 and esta5("20/vecinos") and "mapa = {}\nfor a, b in calles:\n    mapa.setdefault(a, []).append(b)\n    mapa.setdefault(b, []).append(a)" in T and "mapa.setdefault(b, []).append(a)" in Z5.cod("20/vecinos"))
# Capítulo 21: ola a ola
T = lee("capitulos/21-ola.md"); LAB = conf(T, "laberinto")[0]; OL = Z5.por_olas(LAB["mapa"]); BA = Z5.corre("21/ola")[0]; BAR, ola5 = BA["mapa"], BA["ola"]; KM5 = {frozenset((a, b)): k for a, b, k in Z5.corre("23/corto")[0]["calles"]}; mide = lambda r: [KM5[frozenset(x)] for x in zip(r, r[1:])]; RU = list(Z5.rutas(BAR, "Casa", "Estación"))
vale("capítulo 21: los programas del texto, y un solo barrio en los dos capítulos", esta5("21/ola", "ola") and {frozenset((a, b)) for a in BAR for b in BAR[a]} == set(KM5) and all(a in BAR[b] for a in BAR for b in BAR[a]) and Z5.corre("20/vecinos")[0]["mapa"].keys() == BAR.keys() and {frozenset(c) for c in Z5.corre("20/vecinos")[0]["calles"]} == set(KM5))
def hilo5(M, a, b):      # por dónde llega la ola: cada sitio, desde cuál se tocó
    V, q = {a: None}, collections.deque([a])
    while q:
        x = q.popleft()
        for y in M[x]:
            if y not in V: V[y] = x; q.append(y)
    r = [b]
    while V[r[0]]: r.insert(0, V[r[0]])
    return tuple(r)
OL3, MEJ = hilo5(BAR, "Casa", "Estación"), min(RU, key=lambda r: sum(mide(r))); CUA = {n: (len(Z5.cuadricula(n)), Z5.caminos(n), Z5.pasos("21/ola", "ola", Z5.cuadricula(n), (0, 0))) for n in (2, 3, 4, 5)}; AD = conf(T, "adivina")[0]
frases("capítulo 21", f"¿Cuántas de las {OL['todas']} casillas libres", f"La salida está a {OL['largo']} pasos. Para saberlo ha mirado {OL['miradas']} casillas", "Son 7 viajes, y nadie", *[f"| {a} | {miles(b)} | {'**' * (n == 5)}{c}{'**' * (n == 5)} |" for n, (a, b, c) in CUA.items()], f"con {miles(10 ** 4)} esquinas son {miles(Z5.pasos('21/ola', 'ola', Z5.cuadricula(99), (0, 0)))} pasos", f"1 + 10 + 100 + … hasta {miles(sum(10 ** k for k in range(7)))} sitios", f"Son {sum(10 ** k for k in range(4))} sitios por lado: **{2 * sum(10 ** k for k in range(4))}**", "Quinientas veces menos" if round(sum(10 ** k for k in range(7)) / (2 * 1111)) == 500 else "?", "a 3 olas de cada una",
       f"la ola dice {ola5(BAR, 'Casa')['Estación']} calles: por el parque y la escuela", f"Ese camino son {' + '.join(map(str, mide(OL3)))} = **{sum(mide(OL3))} minutos**", f"Hay otro con {pal(len(MEJ) - 1)} calles, por el parque, la plaza y el puerto. Son {' + '.join(map(str, mide(MEJ)))} = **{sum(mide(MEJ))}**")
vale("capítulo 21: los caminos de la grieta", baja(OL3) == ["casa", "parque", "escuela", "estación"] and baja(MEJ) == ["casa", "parque", "plaza", "puerto", "estación"] and ola5(BAR, "Casa")["Estación"] == len(OL3) - 1 == 3)
vale("capítulo 21: la ola da lo mínimo", all(ola5(BAR, a)[b] == min(len(r) - 1 for r in Z5.rutas(BAR, a, b)) for a in BAR for b in BAR if a != b) and OL["largo"] == Z5.con_brujula(LAB["mapa"], False)["largo"] and LAB["maneras"] == ["ola"])
def tarde5(n):      # apuntando al sacar, y no al meter: cuántas veces se mete algo en la cola
    M = Z5.cuadricula(n); P, q, k = {}, collections.deque([((0, 0), 0)]), 1
    while q:
        x, d = q.popleft(); P[x] = d
        for y in M[x]:
            if y not in P: q.append((y, d + 1)); k += 1
    return P, k
P6, K6 = tarde5(6); JA = Z5.olas(Z5.jarras(3, 5), (0, 0)); DP5 = ola5(BAR, "Plaza"); cam3 = sum(len(r) == 4 for r in RU)
frases("capítulo 21, soluciones", "1. El museo y la estación. A los demás", f"4. Hacen falta {Z5.olas(Z5.caballo, (0, 0))[7, 7]}. Cada punto", f"5. También {min(d for s, d in JA.items() if 4 in s)}. Llena la de 5", f"Entran {K6} veces, y no {len(P6)}", "En una cuadrícula de 49 esquinas", f"7. Son {cam3}. Además", "y la meta está a 6 olas", "Con una jarra de 3 y otra de 5, ¿cuántos movimientos hacen falta para tener 4 litros", "Llena la de 5, echa 3 en la otra, vacía la pequeña y pásale los 2 que quedan. Llena otra vez la de 5 y acaba de llenar la pequeña, que solo admite 1: en la grande quedan 4")
vale("capítulo 21: soluciones", sorted(x for x in DP5 if DP5[x] == 2) == ["Estación", "Museo"] and max(DP5.values()) == 2 and P6 == ola5(Z5.cuadricula(6), (0, 0)) and K6 == sum(math.comb(a + b, a) for a in range(7) for b in range(7)))
s21 = (0, 0)
for s in ((0, 5), (3, 2), (0, 2), (2, 0), (2, 5), (3, 4)): s21 = s if s in Z5.jarras(3, 5)(s21) else None
vale("capítulo 21: los cuatro litros, movimiento a movimiento", s21 == (3, 4)); vale("capítulo 21: Facebook", AD["opciones"][AD["acierto"]] == "Menos de 5" and AD["barras"][0]["n"] == 4.74 and AD["barras"][0]["texto"] == "4,74" and "721 millones" in AD["idea"] and "la segunda ola ya serían 10 000, y la cuarta, cien millones" in AD["nota"] and 100 ** 2 == 10 ** 4 and 100 ** 4 == 10 ** 8 and "arxiv.org/abs/1111.4570" in T)
vale("capítulo 21: los talleres", [x["ejemplos"] for x in conf(T, "taller")] == [["ola"], ["rio"]] and corre("21/rio").startswith("7 viajes") and corre("21/rio").count("(") == 8)
# Capítulo 22: hasta el fondo
T = lee("capitulos/22-fondo.md"); L22 = conf(T, "laberinto")[0]; FO = Z5.al_fondo(L22["mapa"]); CU = conf(T, "cubo")[0]; AN = conf(T, "antes"); EX = conf(T, "excava")[0]; TR22 = Z5.programa("22/trozos"); OR = Z5.corre("22/orden")[0]; TOR, orden5 = OR["tortilla"], OR["orden"]
def zonas5(D):
    M = {(f, c): [(a, b) for a, b in ((f, c + 1), (f + 1, c), (f, c - 1), (f - 1, c)) if 0 <= a < len(D) and 0 <= b < len(D[0]) and D[a][b] == "."] for f in range(len(D)) for c in range(len(D[0])) if D[f][c] == "."}
    return TR22["trozos"](M)
roto5 = [list(f) for f in CU["dibujo"]]; roto5[CU["agujero"][0]][CU["agujero"][1]] = "."
vale("capítulo 22: los programas del texto", esta5("22/trozos", "fondo", "trozos") and esta5("22/orden", "orden") and L22["mapa"] == LAB["mapa"] and L22["maneras"] == ["fondo", "ola"])
frases("capítulo 22", f"¿Encontrará el camino de {OL['largo']} pasos?", f"por un camino de **{FO['largo']} pasos**. Ha vuelto atrás {FO['atras']} veces. A cambio ha pisado {FO['miradas']} casillas, y la ola miraba {OL['miradas']}", f"Son {EX['filas'] * EX['columnas']} salas y {EX['filas'] * EX['columnas'] - 1} tabiques tirados", "El programa empieza por la primera de la lista, «servir»", "Siempre prueba derecha, abajo, izquierda y arriba" , "Dice que empieces por el alquiler. Pero para el alquiler hacía falta la cuenta, y es la última")
vale("capítulo 22: el cubo y los trozos", zonas5(CU["dibujo"]) == 6 and "seis zonas" in CU["idea"] and zonas5(["".join(f) for f in roto5]) == 5 and CU["dibujo"][CU["agujero"][0]][CU["agujero"][1]] == "#" and corre("22/trozos").strip() == "2" and "Setenta salas" in EX["idea"] and EX["filas"] * EX["columnas"] == 70)
bien22 = lambda A, o: sorted(o) == sorted(A) and all(o.index(y) < o.index(x) for x in A for y in A[x]); PP = Z5.corre("22/papeleo")[0]; MALO = PP["orden"](PP["papeles"])
vale("capítulo 22: el orden", bien22(TOR, orden5(TOR)) and AN[0]["casos"][0]["antes"] == TOR and next(iter(TOR)) == "servir" and orden5({**TOR, "servir": ["sacar la foto", "poner la mesa"], "sacar la foto": ["cuajar"]})[-1] == "servir" and AN[1]["casos"][0]["antes"] == PP["papeles"] and not any(bien22(PP["papeles"], list(o)) for o in H.itertools.permutations(PP["papeles"])) and (MALO[0], MALO[-1]) == ("alquiler", "cuenta") and PP["papeles"]["alquiler"] == ["cuenta"])
def se_queja(f, *a):
    try: f(*a)
    except RecursionError: return True
    return False
vale("capítulo 22: sin marcas, da vueltas; y un pasillo largo no cabe", se_queja(orden5, PP["papeles"]) and se_queja(TR22["fondo"], {i: [j for j in (i - 1, i + 1) if 0 <= j < 5000] for i in range(5000)}, 0, set()) and not se_queja(TR22["fondo"], {i: [j for j in (i - 1, i + 1) if 0 <= j < 500] for i in range(500)}, 0, set()))
class Fila(dict):      # un conjunto que se acuerda del orden
    def add(s, x): s[x] = 1
V22 = Fila(); TR22["fondo"](BAR, "Casa", V22); POP = eval(corre("21/ola", ("popleft", "pop"))); libres22 = [x for x in TOR if not TOR[x] and x != "pelar"]
frases("capítulo 22, soluciones", f"1. {junta5(list(V22)).capitalize()}.", "2. Ola, fondo, fondo y ola", "así que 10 − 7 = 3", "3. Tres.", f"4. Batir los huevos, calentar el aceite o poner la mesa", f"Al museo le sale un {POP['Museo']}, y está a {ola5(BAR, 'Casa')['Museo']} calles", "6. Son 99", "Excavas un laberinto de 100 salas", "un pasillo de 5000 casillas", "Hay 10 personas y 7 amistades")
vale("capítulo 22: soluciones", sorted(libres22) == ["batir los huevos", "calentar el aceite", "poner la mesa"] and set(POP) == set(BAR) and [x for x in BAR if POP[x] != ola5(BAR, "Casa")[x]] == ["Museo"])
# Capítulo 23: el camino más corto
T = lee("capitulos/23-camino.md"); CT = conf(T, "corto")[0]; E23 = Z5.corre("23/corto")[0]; corto5 = E23["corto"]; BRU = conf(T, "laberinto")[0]["mapa"]; OB, BB = Z5.por_olas(BRU), Z5.con_brujula(BRU); CA23 = {n: (Z5.con_monton(Z5.carreteras(n)), Z5.mirando(Z5.carreteras(n))) for n in (100, 1000, 10 ** 4)}
def mapa5(K): M = collections.defaultdict(list); [(M[a].append((b, k)), M[b].append((a, k))) for a, b, k in K]; return M
CAL = [tuple(x) for x in CT["calles"]]; DC, DE, DU = (corto5(mapa5(CAL), x) for x in ("Casa", "Estación", "Puerto")); mas = lambda d: min((sum(mide(r)) + d * (len(r) - 1), r) for r in RU)
vale("capítulo 23: el programa del texto, y el mismo barrio", esta5("23/corto", "corto") and "import heapq\n\ndef corto" in T and CAL == E23["calles"] and set(CT["sitios"]) == set(BAR) and CT["inicio"] == "Casa")
vale("capítulo 23: acierta siempre", all(DC[b] == min(sum(mide(r)) for r in Z5.rutas(BAR, "Casa", b)) for b in BAR if b != "Casa") and all(a[0] == b[0] for a, b in CA23.values()) and all(corto5(M, 0) == Z5.mirando(M)[0] for s in range(40) for M in [Z5.carreteras(30, s)]))
PLA = sorted({sum(mide(r)) for r in (("Casa", "Plaza"), ("Casa", "Mercado", "Plaza"), ("Casa", "Parque", "Plaza"))}, reverse=True)
frases("capítulo 23", f"En un barrio de ocho sitios ya hay {len(RU)}", f"hay una calle directa, de {KM5[frozenset(('Casa', 'Plaza'))]} minutos", f"Primero valía {PLA[0]}, después {PLA[1]}, por el mercado, y al final {PLA[2]}, por el parque", f"La estación empezó valiendo {DC['Escuela'] + KM5[frozenset(('Escuela', 'Estación'))]} y acabó en **{DC['Estación']}**", f"y contesta: {DC['Estación']} minutos, por aquí", *[f"| {miles(n)} | {miles(2 * n - 1)} | {miles(b[1])} | {'**' * (n == 10 ** 4)}{miles(a[1])}{'**' * (n == 10 ** 4)} |" for n, (a, b) in CA23.items()], "hace cuarenta veces menos trabajo" if 40 < CA23[10 ** 4][1][1] / CA23[10 ** 4][0][1] < 45 else "?", f"Las dos encuentran un camino de {OB['largo']} pasos. La ola mira {OB['miradas']} casillas, y la brújula, **{BB['miradas']}**", "`if aqui not in mejor`",
       "gasta 5. Por la cima gasta 8 subiendo, y bajando recupera 6. **En total, 2.**", "Dice 5.")
vale("capítulo 23: la brújula y la batería", OB["largo"] == BB["largo"] and all(Z5.con_brujula(M)["largo"] == Z5.por_olas(M)["largo"] for s in range(300) for M in [["".join("A" if (f, c) == (0, 0) else "B" if (f, c) == (6, 6) else "#" if random.Random(s * 100 + f * 7 + c).random() < .22 else "." for c in range(7)) for f in range(7)]] if (6, 6) in Z5.olas(lambda p: Z5.lados(M, *p), (0, 0))) and eval(corre("23/bateria")) == {"Pueblo": 0, "Valle": 5, "Cima": 8} and '("Valle", 5), ("Cima", 8)' in Z5.cod("23/bateria") and '("Valle", -6)' in Z5.cod("23/bateria"))
SIN = corto5(mapa5([k for k in CAL if set(k[:2]) != {"Parque", "Plaza"}]), "Casa"); QU = sorted((max(DC[x], DE[x]), x) for x in BAR)
frases("capítulo 23, soluciones", "1. " + junta5([f"{x.lower()} {DU[x]}" for x in sorted((x for x in BAR if x != "Puerto"), key=lambda x: (DU[x], x == "Escuela"))]).capitalize(), f"2. Son {SIN['Estación']}, por el mercado, la plaza y el puerto", f"tiene cuatro calles y sube a {sum(mide(MEJ)) + 3 * 4}. El de la plaza directa tiene tres, y se queda en {mas(3)[0]}", f"5. En la {QU[0][1].lower()}, a los {QU[0][0]} minutos. Tú llegas en {DC['Plaza']}, y tu amiga, en {DE['Plaza']}", "todas tardan 3 minutos más", "7. Hacen falta n − 1", "como mucho n − 1 tramos", "En 1956 había que enseñar al público", "Puso 64 ciudades", "no pasan de 1, no sale")
def vueltas(M, a):      # el otro algoritmo: repasar todas las carreteras mientras algo mejore
    D, n = {x: math.inf for x in M}, 0; D[a] = 0
    while True:
        cambia = False
        for x in M:
            for y, k in M[x]:
                if D[x] + k < D[y]: D[y] = D[x] + k; cambia = True
        if not cambia: return D, n
        n += 1
BAT = Z5.corre("23/bateria")[0]["mapa"]; vale("capítulo 23: soluciones", mas(3)[1] == ("Casa", "Plaza", "Puerto", "Estación") and QU[0][0] < QU[1][0] and vueltas(BAT, "Pueblo")[0]["Valle"] == 2 and all(vueltas(M, 0)[1] <= 29 for s in range(30) for M in [Z5.carreteras(30, s)]) and vueltas(Z5.carreteras(30), 0)[0] == corto5(Z5.carreteras(30), 0))
# Capítulo 24: unirlo todo por menos
T = lee("capitulos/24-unir.md"); CB = conf(T, "cable")[0]; E24 = Z5.corre("24/cable")[0]; PUE, TRA, cable5 = E24["pueblos"], E24["tramos"], E24["cable"]; MAN = Z5.maneras(PUE, TRA); EL = E24["elegidos"]; total = lambda l: sum(x[0] for x in l); con = lambda T, a, b, k: [(k if {x, y} == {a, b} else n, x, y) for n, x, y in T]
vale("capítulo 24: el programa del texto, y los mismos pueblos", esta5("24/cable", "cable") and [(k, a, b) for a, b, k in CB["tramos"]] == TRA and list(CB["pueblos"]) == PUE and len(PUE) == 8 and len(TRA) == 13 and len({k for k, _, _ in TRA}) == 13)
ARB = collections.defaultdict(dict); [(ARB[a].__setitem__(b, k), ARB[b].__setitem__(a, k)) for k, a, b in EL]; CD = next(Z5.rutas(ARB, "Cala", "Duna")); kmc = sum(ARB[x][y] for x, y in zip(CD, CD[1:])); SUE = [x for x in PUE if x in Z5.olas(lambda p: [y for y in ARB[p] if {p, y} != {"Era", "Faro"}], "Faro")]
frases("capítulo 24", f"Hay {pal(len(TRA))} sitios por donde", f"Con {pal(len(PUE))} pueblos son siempre **{pal(len(EL))} tramos**", f"Hay {len(MAN)} maneras de unirlos con siete tramos. La peor gasta {max(MAN)[0]} km. La mejor, **{min(MAN)[0]}**", "De Cala a Duna hay un tramo directo de 11 km", f"pasa por {junta5(list(CD[1:-1]))}. Son **{kmc} km**", f"Corta el cable entre Era y Faro: {junta5([x for x in ('Faro', 'Duna', 'Hoya')])} se quedan aislados", *[f"| {n} | {math.comb(n, 2)} | {x} |" for n, x in ((5, 5 ** 3), (10, miles(10 ** 8)), (20, f"**{miles(20 ** 18 // 10 ** 18)} trillones**"))], f"el goloso ordena {math.comb(20, 2)} tramos")
arbol5 = lambda n: sum(Z5.grupos(range(n), [(1, a, b) for a, b in S]) == 1 for S in H.itertools.combinations(list(H.itertools.combinations(range(n), 2)), n - 1)); az24 = random.Random(24)
vale("capítulo 24: el goloso acierta siempre", total(EL) == min(MAN)[0] == 63 and sum(m[0] == 63 for m in MAN) == 1 and set(SUE) == {"Faro", "Duna", "Hoya"} and 20 ** 18 % 10 ** 18 == 0 and [arbol5(n) for n in (3, 4, 5)] == [3, 16, 125] and all(total(cable5(range(6), K)) == min(Z5.maneras(range(6), K))[0] for _ in range(60) for K in [[(az24.randint(1, 30), a, b) for a, b in H.itertools.combinations(range(6), 2)]]))
GRA, CAR = cable5(PUE, con(TRA, "Gala", "Hoya", 0)), cable5(PUE, con(TRA, "Era", "Faro", 20)); ELI = {p: min(t for t in TRA if p in t) for p in PUE}; Q24 = sorted(set(ELI.values()))
frases("capítulo 24, soluciones", "1. Son 29", "Para unir 30 pueblos", "hay que pasar de 30 a 1", "[en 1926](https://mathshistory", f"2. Con {total(GRA)}. Hoya ya está unida a Gala, y el tramo de 15", f"3. Son {total(CAR)}. El tramo de Cala a Duna, de 11", "sube de 5 a 20 km", "5. Con 5. Empiezas con ocho", f"Sale la de {max(MAN)[0]} km", "Alba y Brisa eligen el mismo, el de {}. Era y Faro, el de {}. Duna el de {}, Cala el de {}, Gala el de {} y Hoya el de {}".format(*[ELI[x][0] for x in ("Alba", "Era", "Duna", "Cala", "Gala", "Hoya")]), f"Son {pal(len(Q24))} tramos y quedan {pal(Z5.grupos(PUE, Q24))} grupos. En la segunda vuelta los une el de {min(k for k, a, b in TRA if Z5.grupos(PUE, Q24 + [(k, a, b)]) == 1)}")
vale("capítulo 24: soluciones", ELI["Alba"] == ELI["Brisa"] and ELI["Era"] == ELI["Faro"] and total([(-k, a, b) for k, a, b in cable5(PUE, [(-k, a, b) for k, a, b in TRA])]) == max(MAN)[0] and not any({a, b} == {"Faro", "Hoya"} for _, a, b in GRA) and any({a, b} == {"Cala", "Duna"} for _, a, b in CAR))
# Parte V: las cuentas que hace la propia página son las mismas
NODO5 = """const [L, C, O, K, T, P, F] = JSON.parse(process.argv[1]); const A = await import("./widgets/laberinto.mjs"), B = await import("./widgets/cubo.mjs"), D = await import("./widgets/antes.mjs"), E = await import("./widgets/corto.mjs"), G = await import("./widgets/cable.mjs"), H = await import("./widgets/rio.mjs"), I = await import("./widgets/excava.mjs"), J = await import("./widgets/lapiz.mjs");
const r = x => [x.camino ? x.camino.length - 1 : null, x.miradas, x.vueltas ?? (x.D ? x.pasos.length - 1 : null)], m = H.mapa(), x = [1, 20, 27, 34].map(s => I.excava(7, 10, s));
console.log(JSON.stringify([L.map(M => { const N = M.map(f => [...f]); return [A.ola, A.fondo, A.brujula].map(f => r(f(N))); }), C.map(B.zonas), O.map(D.orden), E.cierra(K, "Casa").map(p => [p.aqui, p.minutos, p.cambia.map(c => [c.otro, c.antes, c.ahora])]), (g => [g.length, g[g.length - 1].puestos.map(i => T[i][2])])(G.goloso(P, T)), [Object.keys(m.D).length, m.L.length, m.D["1111"]], x.map(R => [new Set(R.filter(p => !p.atras).map(p => p.va)).size, R.filter(p => p.de !== undefined).length]), F.map(f => Object.values(J.cuenta(f)).filter(n => n % 2).length)]))"""
azL = random.Random(5); LL5 = [LAB["mapa"], BRU] + [["".join("A" if (f, c) == (0, 0) else "B" if (f, c) == (5, 7) else "#" if azL.random() < .2 else "." for c in range(8)) for f in range(6)] for _ in range(40)]; LL5 = [M for M in LL5 if Z5.punta(M, "B") in Z5.olas(lambda p: Z5.lados(M, *p), Z5.punta(M, "A"))]
s5 = subprocess.run(["node", "--input-type=module", "-e", NODO5, json.dumps([LL5, [CU["dibujo"], ["".join(f) for f in roto5]], [TOR, PP["papeles"]], CT["calles"], CB["tramos"], PUE, FI + [TRI]])], cwd=RAIZ, capture_output=True, text=True); s5 = json.loads(s5.stdout or "null")
def nube(M): a, b, c = Z5.por_olas(M), Z5.al_fondo(M), Z5.con_brujula(M); return [[a["largo"], a["miradas"], a["largo"]], [b["largo"], b["miradas"], b["atras"]], [c["largo"], c["miradas"], None]]
def cierra5(K, a):
    M, P, C, R = mapa5(K), {a: 0}, {}, []
    while P:
        x = min(P, key=lambda p: (P[p], p)); m = P.pop(x); C[x] = m; c = []
        for y, k in M[x]:
            if y not in C and (y not in P or m + k < P[y]): c.append([y, P.get(y), m + k]); P[y] = m + k
        R.append([x, m, c])
    return R
vale("parte V: los visualizadores hacen la misma cuenta que Python", len(LL5) > 20 and s5 and s5[0] == [nube(M) for M in LL5] and s5[1] == [6, 5] and s5[2] == [{"orden": orden5(TOR)}, {"circulo": ["cuenta", "contrato", "padrón", "alquiler", "cuenta"]}] and s5[3] == cierra5(CAL, "Casa") and s5[4][0] == 13 and sorted(s5[4][1]) == sorted(k for k, _, _ in EL) and s5[5] == [10, 10, 7] and all(x == [70, 69] for x in s5[6]) and s5[7] == [2, 4, 4, 0])
# Parte VI: cuando no hay manera
import datos6 as Z6
for f, h in Z6.DATOS.items(): vale(f"{f} es lo que sale hoy", js(f) == json.loads(json.dumps(h())))
def esta6(f, *cuales): B = re.split(r"\n\n(?=\S)", Z6.cod(f)); return all(any(b.startswith(f"def {c}(") and b in T for b in B) for c in cuales)
dec = lambda x, n=1: f"{x:.{n}f}".replace(".", ",")
# Capítulo 25: difíciles de verdad
T = lee("capitulos/25-dificil.md"); V25 = conf(T, "visita")[0]["figuras"]; K25 = conf(T, "colorea")[0]["casos"]; PK = js("datos/25/pico.json"); X25 = Z6.corre("25/exacta"); NU, IDA = X25[0]["numeros"], Z6.nodo("return [D[0].map(f => W.visita.busca(f)), D[1].map(k => W.colorea.reparte(k)), D[1].map(k => W.colorea.reparte({ ...k, turnos: k.turnos - 1 }).sale)]", V25, K25)
def vecinas(F): M = {x: set() for x in F["puntos"]}; [(M[l[0]].add(l[1]), M[l[1]].add(l[0])) for l in F["lineas"]]; return M
def dos_colores(M):
    C = {}; q = [next(iter(M))]; C[q[0]] = 0
    for x in q:
        for y in M[x]:
            if y not in C: C[y] = 1 - C[x]; q.append(y)
            elif C[y] == C[x]: return None
    return sorted(collections.Counter(C.values()).values()) if len(C) == len(M) else None
V20, V11 = map(vecinas, V25); vuelta = IDA[0][0]["camino"]
vale("capítulo 25: las dos vueltas", len(V20) == 20 and len(V25[0]["lineas"]) == 30 and all(len(v) == 3 for v in V20.values()) and Z6.bolas(list(V20), V25[0]["lineas"]) == 30 and sorted(vuelta) == sorted(V20) and all(b in V20[a] for a, b in zip(vuelta, vuelta[1:] + vuelta[:1])) and len(V11) == 11 and len(V25[1]["lineas"]) == 18 and Z6.bolas(list(V11), V25[1]["lineas"]) == 0 and IDA[0][1]["camino"] is None and dos_colores(V11) == [5, 6])
def pisa(M):      # la misma búsqueda que en la página, contando lo que pisa
    N = list(M); k = 1
    def sigue(c):
        nonlocal k
        if len(c) == len(N): return N[0] in M[c[-1]]
        for y in O[c[-1]]:
            if y not in c:
                k += 1
                if sigue(c + [y]): return True
        return False
    O = {x: [] for x in M}; [(O[a].append(b), O[b].append(a)) for a, b in F["lineas"]]; r = sigue([N[0]]); return r, k
F = V25[0]; P20 = pisa(V20); F = V25[1]; P11 = pisa(V11)
vale("capítulo 25: lo que pisa el programa, contado en Python", (P20, P11) == ((True, IDA[0][0]["pisadas"]), (False, IDA[0][1]["pisadas"])))
SUMAS = collections.Counter(sum(c) for k in range(len(NU) + 1) for c in H.itertools.combinations(NU, k)); ta = lambda n: 2 ** n / 1e7
frases("capítulo 25", f"encuentra una vuelta pisando {P20[1]} puntos", f"para saberlo ha pisado **{P11[1]}**", "En 1857, William Rowan Hamilton inventó [un juego con veinte puntos](https://mathworld", "¿Hay algunos que sumen justo {}?".format(X25[0]["meta"]), " + ".join(map(str, eval(X25[1].split("\n")[0]))) + ". Encontrarla", f"ha costado **{X25[0]['probados']} grupos**", f"| 10 | {2 ** 10} | Un instante |", f"| 30 | {miles(2 ** 30)} | Casi 2 minutos |", f"| 50 | {2 ** 50 // 10 ** 12} billones | Más de 3 años |", f"| 70 | {2 ** 70 // 10 ** 18} trillones | **{dec(ta(70) / 31557600 / 1e6)} millones de años** |",
       "en 1971 Stephen Cook y Leonid Levin", "vale un millón de dólares](https://www.claymath.org/millennium/p-vs-np/)", "qué pasa con 200 exámenes y tres turnos", f"Con 300 parejas que se pisan sobra sitio, y salen a la primera: 200 exámenes, {PK['mediana'][0]} turnos puestos. Con 600", f"donde unos salen y otros no: {max(PK['mediana'])}", "Entre 2005 y 2006 se calculó [el recorrido más corto por 85\u202f900 puntos](https://www.math.uwaterloo.ca/tsp/pla85900/")
vale("capítulo 25: la suma exacta", SUMAS[X25[0]["meta"]] == 1 and SUMAS[369] == 0 and len(NU) == 10 and corre("25/exacta", ("= 336", "= 369")).split() == ["None", "1024", "grupos", "probados"] and corre("25/exacta", ("= 336", "= 369"), ("139]", "139, 500]")).split()[1] == "2048" and 105 < ta(30) < 120 and 3 < ta(50) / 31557600 < 4)
def cuantas_maneras(k):      # repartos que valen, contando como distintos los que solo cambian de número
    M = vecinas(k); N = list(M); fij = k.get("fijos", {})
    def sigue(P):
        x = min((y for y in N if y not in P), key=lambda y: -len([z for z in M[y] if z in P]), default=None)
        return 1 if x is None else sum(sigue({**P, x: t}) for t in range(1, k["turnos"] + 1) if all(P.get(y) != t for y in M[x]))
    return sigue(dict(fij))
vale("capítulo 25: los tres casos", [cuantas_maneras(k) for k in K25] == [2, 6, 1] and [len(k["puntos"]) for k in K25] == [8, 9, 16] and [len(k["lineas"]) for k in K25] == [11, 16, 56] and all(all(r["sale"][l[0]] != r["sale"][l[1]] for l in k["lineas"]) for r, k in zip(IDA[1], K25)) and IDA[2] == [None] * 3)
TU, SU = Z6.corre("25/turnos")[0], Z6.corre("25/sudoku")[0]; vale("capítulo 25: los talleres son los casos del visualizador", esta6("25/turnos", "reparte") and Z6.cod("25/turnos").split("pisan = ")[0] == Z6.cod("25/sudoku").split("casillas = ")[0] and {k: set(v) for k, v in TU["pisan"].items()} == vecinas(K25[1]) and TU["reparte"](TU["pisan"], [1, 2, 3], {}) == IDA[1][1]["sale"] and {f"{f + 1}-{c + 1}": v for (f, c), v in SU["sale"].items()} == IDA[1][2]["sale"] and {f"{f + 1}-{c + 1}": {f"{a + 1}-{b + 1}" for a, b in v} for (f, c), v in SU["pisan"].items()} == vecinas(K25[2]) and [x["ejemplos"] for x in conf(T, "taller")] == [["exacta"], ["turnos", "sudoku"]])
MU = [300, 400, 460, 500, 600]; vale("capítulo 25: las barras, y la misma cuenta en Python", PK["parejas"] == Z6.PAREJAS and [list(x) for x in Z6.barras(MU)] == [[PK[c][PK["parejas"].index(p)] for c in ("mediana", "salen", "rinde")] for p in MU] and all(list(Z6.prueba(Z6.inventa(200, p, p * 1000 + i))) == x for p, i, x in Z6.nodo("return D[0].map(([p, i]) => { const x = W.pico.prueba(W.pico.inventa(200, p, p * 1000 + i)); return [p, i, [x.sale, x.veces]]; })", [[300, 1], [420, 2], [440, 5], [500, 4], [520, 7], [600, 3]])) and PK["mediana"][0] == 200 and PK["mediana"][-1] < 200 and PK["salen"][0] == 101 and PK["salen"][-1] == 0)
frases("capítulo 25, ejercicios", f"41 + 67 + 94 + 139 son {41 + 67 + 94 + 139}", "se llega a 369", f"sí, son {41 + 67 + 94 + 139}", f"probar los {2 ** 10} grupos. Y no se puede", "Con 30 números tarda un minuto. ¿Y con 40?", f"Unas {round(1024 / 60)} horas", "1024 veces más grupos, y 1024 minutos", "7. Cinco y seis")
vale("capítulo 25: los números del ejercicio están en el taller", {41, 67, 94, 139} <= set(NU))
# Capítulo 26: casi lo mejor
T = lee("capitulos/26-casi.md"); RE = conf(T, "recados")[0]; MP = js("datos/26/mapas.json"); P50 = [tuple(x) for x in RE["sitios"]]; L50 = {"v": Z6.vecino(P50)}; D50, CAM = Z6.descruza(P50, L50["v"]); mide5 = lambda r: Z6.largo(P50, r); CAB = Z6.cable(P50); BOLA = conf(T, "hoyos")[0]["alturas"]; CJ = conf(T, "cajas")[0]; RU6 = Z6.corre("26/ruta"); ME = MP["recorrido"]
vale("capítulo 26: el mapa", P50 == Z6.CINCUENTA and len(P50) == 50 and sorted(ME) == list(range(50)) and round(mide5(ME)) == RE["mejor"] == 575 and CAB < mide5(ME) < mide5(D50) < mide5(L50["v"]) and Z6.descruza(P50, ME)[1] == 0)
frases("capítulo 26", f"un número de {len(str(math.factorial(49) // 2))} cifras", f"salen {round(mide5(L50['v']))} km", f"Con {CAM} cambios se queda en {round(mide5(D50))}. El mejor mide **{RE['mejor']}**. Te pasas en un {round(100 * (mide5(D50) / mide5(ME) - 1))} %", f"Son {miles(js('datos/26/taller.json')['ruta']['visto']['pasos'])} pasos. Probar todos los órdenes serían {miles(math.factorial(15) // 2)} recorridos", f"inventado {MP['mapas']} mapas de cada tamaño",
       *["| {} | {} % | {} | {} |".format(f["sitios"], dec(f["cercano"]), ("**{} %**" if f["sitios"] == 100 else "{} %").format(dec(f["descruzado"])), f"{f['clavados']} de 30" if f["clavados"] else "Ninguna") for f in MP["filas"]],
       f"Por orden salen {len(Z6.programa('26/cajas')['primera'](CJ['cosas'], 10))} cajas. Empezando por las que más pesan, {len(Z6.programa('26/cajas')['primera'](sorted(CJ['cosas'], reverse=True), 10))}", f"todo pesa {sum(CJ['cosas'])} kg, y en cuatro caben 40", f"el cable mínimo: {round(CAB)} km. Con {round(mide5(D50))}", f"te pasas en un {math.ceil(100 * (mide5(D50) / CAB - 1))} % como mucho", "mejora de 10⁻³⁶: un cero, una coma, 35 ceros y un 1", "En 2020, tres investigadores [lo bajaron un poco más](https://arxiv.org/abs/2007.01409)", "En 1976 se consiguió bajar del doble a una vez y media", f"mide {round(mide5(D50))}, y hay uno de {RE['mejor']}")
vale("capítulo 26: los programas", esta6("26/ruta", "descruza") and len(RU6[0]["sitios"]) == 16 and RU6[1].split("\n")[0].startswith("511 km") and RU6[0]["sitios"] == Z6.mapa(16, 40, 5, 1, 19, 12) and Z6.corre("26/cajas")[0]["cosas"] == CJ["cosas"] and CJ["cabe"] == 10 and sum(CJ["cosas"]) > 40 and f"{1e-36:.36f}".replace(".", ",") == "0," + "0" * 35 + "1" and [x["ejemplos"] for x in conf(T, "taller")] == [["ruta"], ["cajas"]])
def mejor10(P):      # el más corto, apuntando lo ya mirado: qué sitios se han pisado y en cuál se está
    D, n = [[math.dist(a, b) for b in P] for a in P], len(P); t = {(1 << j, j): D[0][j] for j in range(1, n)}
    for S in range(2, 1 << n, 2):
        for j in range(1, n):
            if S >> j & 1 and S != 1 << j: t[S, j] = min(t[S ^ 1 << j, i] + D[i][j] for i in range(1, n) if S >> i & 1 and i != j)
    return min(t[(1 << n) - 2, j] + D[j][0] for j in range(1, n))
DIEZ = []
for s in range(30):
    azd = random.Random(s); P = [(azd.randint(3, 97), azd.randint(3, 97)) for _ in range(10)]; DIEZ.append((Z6.largo(P, Z6.vecino(P)), Z6.largo(P, Z6.descruza(P, Z6.vecino(P))[0]), mejor10(P)))
vale("capítulo 26: la tabla, en los mapas de diez sitios", [round(100 * sum(x[k] / x[2] - 1 for x in DIEZ) / 30, 1) for k in (0, 1)] == [MP["filas"][0]["cercano"], MP["filas"][0]["descruzado"]] and sum(x[1] < x[2] + 1e-6 for x in DIEZ) == MP["filas"][0]["clavados"] and [f["sitios"] for f in MP["filas"]] == [10, 20, 50, 100])
AR = Z6.arranques(); frases("capítulo 26, la grieta y las soluciones", "hemos descruzado mil órdenes al azar", f"El más corto ha salido de {round(min(AR))} km. **Ninguno ha llegado a {RE['mejor']}.**", f"entre {round(min(AR))} y {round(max(AR))} km", "5 + 5 + 3 + 3 = 16. Por los lados, 3 + 4 + 3 + 4 = 14", "Tu recorrido mide 300 km, y el cable, 250", "Un 20 % como mucho: 300 entre 250 es 1,2, y el mejor no baja de 250", "Trece cosas de 6 kg, en cajas de 10", f"Pesan {13 * 6} kg: ocho cajas. Pero dos no caben juntas, así que son trece", "las esquinas de un rectángulo de 3 por 4")
vale("capítulo 26: cuentas de las soluciones", len(AR) == 1000 and math.hypot(3, 4) == 5 and math.ceil(78 / 10) == 8 and len(Z6.programa("26/cajas")["primera"]([6] * 13, 10)) == 13)
azc = random.Random(26); vale("capítulo 26: dos cajas a medias, nunca", all(sum(2 * sum(b) <= 10 for b in Z6.programa("26/cajas")["primera"]([azc.randint(1, 10) for _ in range(azc.randint(1, 30))], 10)) <= 1 for _ in range(300)))
def doblado(P):      # el cable, ida y vuelta, saltándose los repetidos
    M = collections.defaultdict(list); [(M[a].append(b), M[b].append(a)) for _, a, b in Z6.programa("24/cable")["cable"](range(len(P)), sorted((math.dist(P[a], P[b]), a, b) for a, b in H.itertools.combinations(range(len(P)), 2)))]; r, q = [], [0]
    while q:
        x = q.pop()
        if x not in r: r.append(x); q.extend(M[x])
    return r
vale("capítulo 26: el cable doblado no pasa del doble", mide5(doblado(P50)) <= 2 * CAB and sorted(doblado(P50)) == list(range(50)))
# Capítulo 27: que decida el azar
T = lee("capitulos/27-azar.md"); PR = Z6.programa("27/primo")["delata"]; TG = conf(T, "testigos")[0]["numeros"]; BJ = conf(T, "baraja")[0]; cal = {n: sum(not PR(a, n) for a in range(2, n - 1)) for n in TG}; es_primo = lambda n: n > 1 and all(n % d for d in range(2, int(n ** .5) + 1)); M39 = 2 ** 127 - 1
vale("capítulo 27: los testigos", TG == [91, 97, 561] and 7 * 13 == 91 and cal[97] == 94 and all(4 * sum(not PR(a, n) for a in range(1, n)) <= n - 1 or es_primo(n) for n in range(9, 1500, 2)) and all(not any(PR(a, n) for a in range(2, n - 1)) for n in range(5, 800) if es_primo(n)) and (2 ** 127 + 1) % 3 == 0)
frases("capítulo 27", "91 es 7 × 13. De los 88 testigos", f"Al 91 lo delatan {88 - cal[91]} de 88. Al 561, {558 - cal[561]} de 558. Al 97, ninguno", "| 1 | 1 vez de cada 4 |", f"| 5 | 1 de cada {4 ** 5} |", f"| 10 | 1 de cada {miles(4 ** 10)} |", "| 20 | **1 de cada billón** |", f"Con uno de {len(str(M39))} cifras", f"Los dos juntos son {js('datos/27/taller.json')['primo']['visto']['pasos']} pasos", f"serían {math.isqrt(M39) // 10 ** 18} trillones de divisiones", "[una norma](https://csrc.nist.gov/pubs/fips/186-5/final)", "desde 10 de los 40 sitios", "unas siete de cada diez veces", f"sale **{sum(x < mide5(ME) + 1e-6 for x in Z6.templados())} de cada 100 veces**", "Descruzar mil órdenes al azar no dio ni una vez con el de 575", "Descruzando salían 390 km", "3 × 3 × 3 = 27 sorteos", "**27 no se puede repartir entre 6.** Tres órdenes salen en 5 sorteos, y los otros tres, en 4", "3 × 2 × 1 = 6 sorteos", "como mucho, una de cada cuatro veces. Repites veinte veces")
SO = Z6.programa("27/baraja")["sorteos"]; vale("capítulo 27: cuentas", 10 ** 12 < 4 ** 20 and es_primo(97) and sorted(SO([0, 1, 2], [0, 1, 2], [0, 1, 2]).values()) == [4, 4, 4, 5, 5, 5] and list(SO([0, 1, 2], [1, 2], [2]).values()) == [1] * 6 and .68 < Z6.empujones() / 1600 < .75 and BOLA == Z6.TERRENO == conf(T, "hoyos")[0]["alturas"] and conf(T, "hoyos")[0]["empuja"] and conf(T, "recados")[0]["sitios"] == RE["sitios"] and conf(T, "recados")[0]["mejor"] == 575 and conf(T, "recados")[0]["azar"] and Z6.corre("27/templa")[0]["sitios"] == RU6[0]["sitios"] and RU6[1].split("\n")[1].startswith("390 km") and esta6("27/primo", "parece_primo") and [x["ejemplos"] for x in conf(T, "taller")] == [["primo"], ["templa"], ["baraja"]])
frases("capítulo 27, soluciones", f"como mucho, 1 vez de cada {4 ** 5}", f"4 × 4 × 4 × 4 = {4 ** 4}. Entre 24", "los 24 órdenes", "La segunda la cambias con probabilidad 1/2, la tercera con 1/3")
vale("capítulo 27: cuatro cartas", 4 ** 4 % math.factorial(4) != 0)
# Parte VI: las cuentas que hace la propia página son las mismas
s6 = Z6.nodo("""const R = W.recados, P = D[0], v = R.vecino(P), d = R.descruza(P, v), A = D[1];
return [v, d.ruta, d.veces, R.cable(P).km, R.largo(P, D[2]), A.map((_, i) => W.hoyos.rueda(A, i).pop()), W.hoyos.fondo(A), W.cajas.primera(D[3], 10), W.cajas.grandes(D[3], 10), W.cajas.alMenos(D[3], 10), D[4].map(n => Array.from({ length: n - 3 }, (_, i) => W.testigos.delata(i + 2, n))), D[4].map(W.testigos.cuantos), W.baraja.todos(false), W.baraja.todos(true)]""", P50, BOLA, ME, CJ["cosas"], TG)
def rueda6(i):
    while (L := [j for j in (i - 1, i + 1) if 0 <= j < len(BOLA) and BOLA[j] < BOLA[i]]): i = min(L, key=lambda j: BOLA[j])
    return i
RT = lee("widgets/recados.mjs"); vale("recados: lo que dice de los cambios malos es la cuenta que hace", bool(m6 := re.search(r"empeora (\d+) km lo acepta \" \+ Math\.round\(100 \* Math\.exp\(-(\d+) / s\.calor\)\)", RT)) and m6[1] == m6[2] and "Math.exp(-g / T)" in RT)
PRI = Z6.programa("26/cajas")["primera"]; CAE = [rueda6(i) for i in range(len(BOLA))]
vale("parte VI: los visualizadores hacen la misma cuenta que Python", s6[:3] == [L50["v"], D50, CAM] and abs(s6[3] - CAB) < 1e-6 and abs(s6[4] - mide5(ME)) < 1e-6 and s6[5] == CAE and s6[6] == BOLA.index(min(BOLA)) and CAE.count(s6[6]) == 10 and len(BOLA) == 40 and s6[7] == PRI(CJ["cosas"], 10) and s6[8] == PRI(sorted(CJ["cosas"], reverse=True), 10) and s6[9] == 5 and s6[10] == [[PR(a, n) for a in range(2, n - 1)] for n in TG] and s6[11] == [n - 3 - cal[n] for n in TG] and s6[12] == SO([0, 1, 2], [0, 1, 2], [0, 1, 2]) and s6[13] == SO([0, 1, 2], [1, 2], [2]))
# Parte VII: proyectos
import datos7 as Z7, itertools, unicodedata
for f, h in Z7.DATOS.items(): vale(f"{f} es lo que sale hoy", js(f) == json.loads(json.dumps(h())))
# Capítulo 28: el horario de una academia
T = lee("capitulos/28-horario.md"); HO = conf(T, "horario"); HR, ME7 = Z7.corre("28/horario"), Z7.corre("28/mejora"); RG = js("datos/28/reglas.json")["sale"]; hu = ME7[0]["huecos"]; TIEMPOS = Z7.RATOS
vale("capítulo 28: los tres visualizadores son la misma academia que el programa", len(HO) == 3 and all(all(k[x] == v for x, v in Z7.ACADEMIA.items()) for k in HO) and [bool(k.get("mejora")) for k in HO] == [False, True, False] and HO[2]["archivo"] == "datos/28/reglas.json" and all(HR[0][x] == Z7.ACADEMIA[x] for x in ("grupos", "materias", "dias", "horas", "aulas", "nunca")))
def cumple(P, reglas=(), aulas=2):
    """P: el rato de cada clase, {(grupo, materia): (día, hora)}. Se mira regla a regla, sin usar los programas del capítulo."""
    porrato = collections.defaultdict(list); [porrato[r].append(c) for c, r in P.items()]; cuantas = lambda i, q, d: sum(c[i] == q and r[0] == d for c, r in P.items()); G = sorted({c[0] for c in P})
    return all(len(L) <= aulas and len({c[0] for c in L}) == len(L) == len({c[1] for c in L}) for L in porrato.values()) and all(r in TIEMPOS and r[0] not in Z7.NUNCA[c[1]] and r[1] not in Z7.NUNCA[c[1]] for c, r in P.items()) and ("sola" not in reglas or all(cuantas(0, g, d) != 1 for g in G for d in Z7.DIAS)) and ("mates" not in reglas or all(r[1] != 19 for c, r in P.items() if c[1] == "Mates")) and ("cierra" not in reglas or ("miércoles", 19) not in P.values()) and ("tres" not in reglas or all(cuantas(1, m, d) <= 3 for m in Z7.MATERIAS for d in Z7.DIAS))
def esperas(P):
    k = 0
    for i in (0, 1):
        for q in {c[i] for c in P}:
            for d in Z7.DIAS:
                h = sorted(r[1] for c, r in P.items() if c[i] == q and r[0] == d); k += sum(b - a - 1 for a, b in zip(h, h[1:]))
    return k
PRI7, FIN7 = HR[0]["horario"], ME7[0]["horario"]; deR = lambda L, C=Z7.CLASES: {c: TIEMPOS[i] for c, i in zip(C, L)}
SEIS = [(g, m) for g in Z7.GRUPOS + ["6.º"] for m in Z7.MATERIAS]; LLENO, TRES = [4, 1, 8, 9, 2, 3, 9, 10, 6, 11, 0, 7, 3, 10, 4, 11, 7, 0, 5, 6, 5, 2, 1, 8], [6, 10, 9, 7, 0, 8, 1, 9, 5, 9, 8, 6, 4, 1, 0, 5, 1, 0, 5, 4]
vale("capítulo 28: los dos horarios valen, y el segundo no tiene huecos", cumple(PRI7) and cumple(FIN7) and len(PRI7) == 20 and esperas(PRI7) == hu(PRI7) == 4 and esperas(FIN7) == hu(FIN7) == 0 and re.findall(r"(?:Huecos|cambio): (\d)", ME7[1]) == ["4", "2", "1", "0"])
vale("capítulo 28: las dieciséis combinaciones de reglas", set(RG) == {" ".join(q) for k in range(5) for q in itertools.combinations(Z7.REGLAS, k)} and all(r is None or (cumple(deR(r["puesto"]), q.split()) and esperas(deR(r["puesto"])) == r["huecos"]) for q, r in RG.items()) and [q for q, r in RG.items() if r is None] == ["sola mates cierra", "sola mates cierra tres"] and {q: r["huecos"] for q, r in RG.items() if r and r["huecos"]} == {"sola tres": 1, "sola mates tres": 1, "sola cierra tres": 2, "mates cierra tres": 1} and deR(RG[""]["puesto"]) == FIN7)
for q in ("sola", "sola mates", "sola cierra", "sola tres", "sola mates cierra", "sola mates tres", "sola cierra tres", "sola mates cierra tres"): vale(f"capítulo 28: el mejor con «{q}», buscado otra vez", (lambda r: r and r["huecos"])(Z7.perfecto(q.split())) == (RG[q] and RG[q]["huecos"]))
quinto = collections.Counter(r[0] for c, r in FIN7.items() if c[0] == "5.º"); LI = [Z7.por_lista(True), Z7.por_lista(False)]
frases("capítulo 28", "Son veinte clases", "ni dos de la misma asignatura, ni tres en total, porque solo hay dos aulas", "En los dos salen los mismos huecos", "Cinco grupos, cuatro asignaturas y dos aulas", "lunes, martes y miércoles, de cuatro a ocho", "Mates no puede los miércoles. Física, los martes. Inglés, los lunes. Y quien da Lengua se va a las seis", f"| Grupo a grupo | {miles(LI[0])} |", f"| Asignatura a asignatura | {miles(LI[1])} |", "| **Primero, la que menos sitios tiene** | **20** |", "Veinte clases, veinte intentos", "tiene cuatro **huecos**", "Con tres cambios, de 4 a 0", "Su hija viene el lunes para una hora. El martes, para otra", "**Las tres juntas, no.**", "Dos cualesquiera, también, y sin huecos", "reparto en turnos](25-dificil.md) del capítulo 25", "llama una de 5.º")
vale("capítulo 28: lo de 5.º es verdad", quinto["lunes"] == 1 and quinto["martes"] == 1)
def esta7(f, *cuales): B = re.split(r"\n\n(?=\S)", Z7.cod(f)); return all(any(b.startswith(f"def {c}(") and b in T for b in B) for c in cuales)
def prueba7(f, *cambios):
    c = Z7.cod(f)
    for a, b in cambios: assert c.count(a) >= 1, (f, a); c = c.replace(a, b)
    e = {}; exec(lee("widgets/taller.mjs").split("String.raw`")[1].split("`;")[0], e); return e["ejecuta"](c)
vale("capítulo 28: lo que se propone en los talleres", esta7("28/horario", "coloca") and Z7.cod("28/horario").split("horario = coloca")[0] == Z7.cod("28/mejora").split("def huecos")[0] and prueba7("28/horario", ('"Mates": ["miércoles"]', '"Mates": ["lunes", "miércoles"]'))["dicho"] == "No cabe\n" and prueba7("28/horario", ('"Lengua": [18, 19]', '"Lengua": [17, 18, 19]'))["dicho"] == "No cabe\n" and prueba7("28/mejora", ("aulas = 2", "aulas = 3"))["dicho"].startswith("Huecos: 3\nCon un cambio: 1\nCon un cambio: 0") and [x["ejemplos"] for x in conf(T, "taller")] == [["horario"], ["mejora"]])
frases("capítulo 28, ejercicios", "cada grupo viene dos tardes, a dos clases cada una", "Quedan tres horas, tres tardes y dos aulas", "Los miércoles, con tres horas, otras tres", "Doce en total, y hacen falta diez", "Se apunta otro grupo, 6.º", "Solo puede a las 16 y a las 17, tres tardes, y de una en una", "18 sitios para 20 clases", "a las 16, a las 18 y a las 19, y el martes a las 17", "3. Uno, el lunes a las 17", "Son 24 clases, y hay 24 sitios", "Se para a los dos millones de pasos", "4. Seis, los mismos que con dos", "Hacen falta diez visitas: cinco grupos, dos tardes cada uno", "caben siete clases, que son tres visitas", "Son nueve, y hacían falta diez", "caben nueve clases, que son cuatro visitas. Los miércoles, ocho, que son otras cuatro. Doce en total")
def caben(dia, aulas):      # clases que pueden darse una tarde con las tres primeras reglas: a cada hora, tantas como aulas o como profes que puedan
    return sum(min(aulas, sum(dia not in Z7.NUNCA[m] and h not in Z7.NUNCA[m] and not (m == "Mates" and h == 19) for m in Z7.MATERIAS)) for h in Z7.HORAS if (dia, h) != ("miércoles", 19))
vale("capítulo 28: las cuentas de las soluciones", 3 * 3 * 2 == 18 and prueba7("28/horario", ('"5.º"]', '"5.º", "6.º"]')).get("basta") == 2000000 and cumple(deR(LLENO, SEIS)) and esperas(deR(LLENO, SEIS)) == 0 and len(deR(LLENO, SEIS)) == 24 and cumple(deR(TRES), ["sola", "mates", "cierra"], 3) and esperas(deR(TRES)) == 0 and sum(r[1] in (16, 17) for r in TIEMPOS) == 6 and [caben(d, 2) for d in Z7.DIAS] == [7, 7, 6] and [caben(d, 3) for d in Z7.DIAS] == [9, 9, 8] and sum(caben(d, 2) // 2 for d in Z7.DIAS) == 9)
vale("capítulo 28: con la primera regla, cada grupo viene dos tardes de dos", all(sorted(collections.Counter(r[0] for c, r in deR(x["puesto"]).items() if c[0] == g).values()) == [2, 2] for q, x in RG.items() if x and "sola" in q.split() for g in Z7.GRUPOS) and not any(all(d not in Z7.NUNCA[m] for m in Z7.MATERIAS) for d in Z7.DIAS))
# Capítulo 29: un corrector ortográfico
T = lee("capitulos/29-corrector.md"); CO7 = conf(T, "corrector"); VE, EX = Z7.VECES, Z7.examen(); cab = Z7.a_un_cambio("cabalo"); CR = Z7.corre("29/corrector")[0]
pal = js("datos/29/palabras.json"); vale("capítulo 29: las palabras", sum(int(k) * len(v.split()) for k, v in pal["veces"].items()) == pal["total"] == len(Z7.PALABRAS) and {p: int(k) for k, v in pal["veces"].items() for p in v.split()} == dict(VE) and len(Z7.PALABRAS) == sum(VE.values()))
por100 = lambda k: round(100 * EX[k] / 10000)
frases("capítulo 29", "Con diez mil erratas, de cada cien", f"leído un libro, el *Quijote*: {miles(len(Z7.PALABRAS))} palabras, y {miles(len(VE))} distintas", f"«que», {miles(VE['que'])}. «caballo», {VE['caballo']}", f"casi la mitad, {miles(sum(v == 1 for v in VE.values()))}, **una sola vez**", f"contra las {miles(len(VE))}. Son {miles(sum(7 * (len(p) + 1) for p in VE))} casillas", f"cómo no mirar las {miles(len(VE))}", f"Con «cabalo» fabrica {len(cab)}", f"**{len(cab)} preguntas, en vez de {miles(sum(7 * (len(p) + 1) for p in VE))} casillas.**", f"| Acierta, eligiendo la más usada | **{por100('bien')}** |", f"| Acertaría, eligiendo una cualquiera | {por100('a suertes')} |", f"| La buena está entre las tres primeras | {por100('entre tres')} |", f"| No se ve: la errata es otra palabra que existe | {por100('no se ven')} |", "está «adiós», que en el *Quijote* sale una vez", f"«dios», que sale {VE['dios']}. Gana «dios»", "Propone «voto». Para «tren», «tres». Para «ordenador», «ordenado»", "[durante un vuelo](https://norvig.com/spell-correct.html), en 2007, sin internet")
llana = lambda p: unicodedata.normalize("NFC", re.sub("[\u0300\u0301\u0308]", "", unicodedata.normalize("NFD", p)))
vale("capítulo 29: lo que propone", [Z7.cerca(p)[0] for p in CO7[0]["prueba"]] == ["caballo", "quijote", "ventana", "había", "vaca"] and VE["adiós"] == 1 and [Z7.cerca(p)[0] for p in CO7[2]["prueba"]] == ["dios", "dios", "sido", "medio", "ninguna"] and [next(x for x in Z7.cerca(p) if llana(x) == p) for p in CO7[2]["prueba"]] == ["adiós", "días", "oído", "médico", "ningún"] and CO7[2]["tildes"] and CO7[1]["examen"] and CO7[3]["mete"] and [(Z7.cerca(p) or [None])[0] for p in CO7[3]["prueba"]] == ["voto", "tres", "ordenado", "tomase", "patada", None] and not any(p in VE for k in CO7 for p in k.get("prueba", [])) and all(p in VE for p in ("ay", "que", "ir")))
vale("capítulo 29: el programa", esta7("29/corrector", "a_un_cambio", "corrige") and all(CR["a_un_cambio"](p) == Z7.a_un_cambio(p) for p in ("cabalo", "sol", "móvil", "a")) and Z7.corre("29/corrector")[1] == "vaca → vaca\nhidalog → hidalgo\nrocin → rocín\nnoces → noches\nbaca → vaca\ntren → tres\n" and " ".join(Z7.cod("29/corrector").split('"""')[1].split()) in " ".join(lee("textos/quijote.txt").split()) and len(Z7.LETRAS) == 33)
sol = {"sol"[:i] + "sol"[i + 1:] for i in range(3)} | {"osl", "slo"}; dos7 = set().union(*map(Z7.a_un_cambio, cab)) - {"cabalo"}; meter = {"abcde"[:i] + x + "abcde"[i:] for i in range(6) for x in Z7.LETRAS}
vale("el capítulo 16 manda al 29", "[corrector ortográfico](29-corrector.md) entero, en el capítulo 29" in lee("capitulos/16-tabla.md"))
frases("capítulo 29, soluciones", "En una palabra de cinco", "Las casillas, el doble", "Es diez veces más probable, aunque «dios» se use cincuenta veces más", "El programa usa 33 letras", "Con «cabalo» salen 428 a un cambio. ¿Por qué a dos no salen 428 × 428", "Una de cada 20 veces alguien olvida la tilde de «adiós». Una de cada 10\u202f000 mete una a", "lo que ha leído acaba en 1615", "Quitando, tres: «ol», «sl» y «so». Al revés, dos: «osl» y «slo». Solo existe «so»", f"Hay seis sitios y 33 letras: {6 * 33}", "Las mismas 428", "Dos: falta la tilde y falta la s", f"Salen {miles(len(dos7))}, y 428 × 428 son {miles(428 ** 2)}", "«adiós» 10 veces y «dios» 500", "De 10 salen 0,5 erratas así, y de 500 salen 0,05")
vale("capítulo 29: cuentas de las soluciones", sol == {"ol", "sl", "so", "osl", "slo"} and sol <= Z7.a_un_cambio("sol") and [x for x in sol if x in VE] == ["so"] and len(cab) == 428 and len(meter) < 198 and "murciélago" not in VE and "murciélagos" in VE and not Z7.cerca("murcielago") and "murciélagos" in set().union(*map(Z7.a_un_cambio, Z7.a_un_cambio("murcielago"))) and 10 / 20 == .5 and 500 / 10000 == .05)
# Capítulo 30: el plano del metro
T = lee("capitulos/30-metro.md"); MC = conf(T, "metro"); RU7 = {q: Z7.rutas("Faro", "Feria", q) for q in ("paradas", "minutos", "cambios")}; VA = Z7.corre("30/metro"); TO = Z7.corre("30/torpe")
vale("capítulo 30: el plano es el de los programas", len(MC) == 2 and all(all(k[x] == v for x, v in json.loads(json.dumps(Z7.METRO)).items()) for k in MC) and [bool(k.get("obras")) for k in MC] == [False, True] and {str(k): v for k, v in VA[0]["lineas"].items()} == Z7.LINEAS == {str(k): v for k, v in TO[0]["lineas"].items()} and VA[0]["cambio"] == TO[0]["cambio"] == Z7.METRO["cambio"] == 4)
def todas(a, b, tope=9):      # todas las rutas sin repetir andén, a lo bruto
    V = collections.defaultdict(list); [(V[x, l].append((y, l, 1, 0, m)), V[y, l].append((x, l, 1, 0, m))) for l, x, y, m in Z7.TRAMOS]; [V[e, l].append((e, k, 0, 1, 4)) for e in Z7.ESTACIONES for l, k in itertools.permutations([l for l in Z7.LINEAS if e in Z7.LINEAS[l]], 2)]; R = []
    def sigue(x, c, p, t, m):
        if x[0] == b: R.append((p, t, m)); return
        for y, l, dp, dt, dm in V[x]:
            if (y, l) not in c: sigue((y, l), c | {(y, l)}, p + dp, t + dt, m + dm)
    for l in Z7.LINEAS:
        if a in Z7.LINEAS[l]: sigue((a, l), {(a, l)}, 0, 0, 0)
    return R
TR7 = todas("Faro", "Feria"); vale("capítulo 30: los tres caminos, mirándolos todos", [RU7[q][:3] for q in ("paradas", "minutos", "cambios")] == [(4, 3, 25), (5, 2, 22), (7, 1, 23)] and min(TR7, key=lambda r: (r[0], r[2])) == (4, 3, 25) and min(TR7, key=lambda r: r[2]) == (5, 2, 22) and min(TR7, key=lambda r: (r[1], r[2])) == (7, 1, 23) and all(min(r[2] for r in todas(a, b)) == Z7.rutas(a, b, "minutos")[2] for a, b in itertools.combinations(Z7.ESTACIONES, 2)))
frases("capítulo 30", "Salen tres caminos distintos", "si llegas por una línea y sigues por otra, cuatro minutos más", "**Plaza puede cerrar, y nadie se queda sin metro**", "cabe en ocho preguntas", "Dos calles se atascan", "Mercado y Río, que no están en el centro, dejan sueltas a dos cada una", "El programa del capítulo 23 no sabe nada de transbordos", "Y para seguir por la línea 2", "Por la 1 se llega antes", "un tramo más, de 4 minutos, entre dos andenes", f"con {len(Z7.ESTACIONES)} estaciones y cuatro líneas. Cambiar de línea cuesta 4 minutos", f"Con prisa, el de {RU7['minutos'][2]} minutos. Con maletas, el de un solo transbordo, aunque tarde uno más", f"Dice {TO[0]['mejor']['Feria']}. Y acabas de ver un camino de {VA[0]['mejor'][('Feria', 4)]}", f"| Por la línea 1 | **{VA[0]['mejor'][('Plaza', 1)]}** | Cambias: sales en el {VA[0]['mejor'][('Plaza', 1)] + 4} |", f"| Por la línea 2 | {VA[0]['mejor'][('Plaza', 2)]} | No te mueves: sales en el **{VA[0]['mejor'][('Plaza', 2)]}** |", f"cierra Plaza con un {TO[0]['mejor']['Plaza']} y tira", f"**{VA[0]['mejor'][('Feria', 4)]}.** La función `corto` es la del capítulo 23, sin tocar una letra", "[en 1933](https://tfl.gov.uk/", "[en 1968](https://supernet.isenberg.umass.edu/braess/paradox-original.pdf)")
vale("capítulo 30: «corto» es la del capítulo 23, y el trozo que se lee es del programa", [b for b in re.split(r"\n\n(?=\S)", Z7.cod("30/metro")) if b.startswith("def corto")] == [b for b in re.split(r"\n\n(?=\S)", Z7.cod("23/corto")) if b.startswith("def corto")] and re.search(r"(?s)```python\n(.*?)```", T)[1].strip() in Z7.cod("30/metro") and [x["ejemplos"] for x in conf(T, "taller")] == [["torpe"], ["metro"]])
vale("capítulo 30: lo que se propone en los talleres", "Feria 13" in prueba7("30/torpe", ("cambio = 4", "cambio = 0"))["dicho"] and "Feria {4: 13}" in prueba7("30/metro", ("cambio = 4", "cambio = 0"))["dicho"] and "Feria {4: 25}" in prueba7("30/metro", ("cambio = 4", "cambio = 6"))["dicho"] and sorted((p, m - 4 * t + 6 * t) for p, t, m in (RU7[q][:3] for q in RU7)) == [(4, 31), (5, 26), (7, 25)])
CI = {e: Z7.trozos(e)[:-1] for e in Z7.ESTACIONES}; vale("capítulo 30: los cierres", not CI["Plaza"] and sorted(CI["Mercado"]) == [["Faro"], ["Playa"]] and sorted(CI["Río"]) == [["Feria"], ["Puerto"]] and max(len(x) for x in CI.values()) == 2)
SIN, CON = Z7.reparto(4000, False), Z7.reparto(4000, True); tar = lambda N, a: max(t for n, t in zip(*Z7.reparto(N, a)) if n)
frases("capítulo 30, la grieta", "4000 coches", "tardan un minuto por cada 100 coches. Dos son anchas: 45 minutos", f"**Todos tardan {round(tar(4000, True) - tar(4000, False))} minutos más**", "el que se sale del atajo pierde otros cinco", "ha contestado bien 4000 veces")
vale("capítulo 30: el atajo", SIN == ([2000, 2000, 0], [65, 65, 40]) and CON == ([0, 0, 4000], [85, 85, 80]) and conf(T, "atajo")[0]["coches"] == 4000 and conf(T, "atajo")[0]["ancha"] == 45 and tar(2000, False) == 55 and tar(2000, True) == 40 and tar(3000, False) == tar(3000, True) == 60 and tar(3200, True) > tar(3200, False) and tar(2800, True) < tar(2800, False) and Z7.reparto(4500, True)[0] == [0, 0, 4500] and Z7.reparto(5000, True)[0][2] < 5000)
dobles = [e for e in Z7.ESTACIONES if sum(e in L for L in Z7.LINEAS.values()) == 2]
frases("capítulo 30, soluciones", "que solo tiene una línea. Plaza tiene dos", "uno por cada estación con dos líneas", f"Son {len(Z7.ESTACIONES)} estaciones", f"¿Sigue valiendo el camino de {RU7['minutos'][2]} minutos", f"El de {RU7['minutos'][2]} sigue valiendo", "Por la línea 4 pasa un tren cada 10 minutos, y por las demás, cada 2", "Con 2000 coches", "con 0 minutos y solo de ida", "un minuto por cada 50 coches. Sin él, uno por cada 200, más 45", "llevas: 0, 1 o 2", "del que lleva 2 no sale ningún tramo de transbordo", f"1. {Z7.rutas('Norte', 'Hospital', 'minutos')[2]} minutos: 6 hasta Plaza, 4 de cambiar, y 6 por la línea 1", f"Hay {sum(len(L) // 2 + 1 for L in Z7.LINEAS.values())} andenes: cuatro líneas de cinco. Tramos de transbordo, {len(dobles)}", "Los transbordos de las otras tres: Mercado, Plaza y Teatro", "5 minutos para la 4 y 1 para las demás", f"Ayuda: de {round(tar(2000, False))} minutos a {round(tar(2000, True))}", "7. De 3000", "Con 3000, las dos cuentas dan 60", "Con hasta 4500 coches, todos usan el atajo", "Son 60 puntos")
vale("capítulo 30: las dos cuentas del atajo", all(abs(tar(N, True) - N / 50) < 1e-9 and abs(tar(N, False) - N / 200 - 45) < 1e-9 for N in (1000, 2000, 3000, 4000, 4500)))
vale("capítulo 30: transbordos", "Plaza" in dobles and "Faro" not in dobles and sorted(set(dobles) - {"Museo", "Campus", "Río"}) == ["Mercado", "Plaza", "Teatro"] and [x[0] for x, y in zip(RU7["minutos"][3], RU7["minutos"][3][1:]) if x[0] == y[0]] == ["Museo", "Río"] and 20 * 3 == 60)
vale("el final del libro: las ocho preguntas llevan a capítulos que existen", [(int(a), [int(x) for x in re.findall(r"\[(\d+)\]", b)]) for a, b in re.findall(r"^\| \*\*(\d)\*\* \| ¿[^|]*\|([^|]*)\|", T, re.M)] == [(1, [1]), (2, [2, 3]), (3, [10, 15]), (4, [14]), (5, [18, 19]), (6, [20]), (7, [25, 26]), (8, [4])] and all(int(a) == int(b) for a, b in re.findall(r"\[(\d+)\]\((\d+)-", T)) and "Son 30 capítulos en siete partes" in lee("index.md") and "Son 30 capítulos en siete partes" in lee("README.md") and len([f for f in indice if re.search(r"/(?!00)\d\d-", f)]) == 30)
# Parte VII: las cuentas que hace la propia página son las mismas
s7 = Z7.nodo("""const H = W.horario, A = D[0], a = H.coloca(A), P = [a.sale]; let m; while (m = H.mejor(A, P[P.length - 1])) P.push(m);
const K = W.corrector, M = K.dicc(D[1]), B = K.bolsa(M), az = K.suerte(29), R = { bien: 0, tres: 0, no: 0 }, E = []; for (let i = 0; i < 10000; i++) { const [p, e] = K.errata(B, az); if (i < 50) E.push([p, e]); const x = K.corrige(M, p, e, i); if (x.que) R.no++; else { R.bien += x.uno === p; R.tres += x.L.slice(0, 3).includes(p); } }
const T = W.metro, C = D[2], V = Object.keys(C.sitios), Q = []; V.forEach((x, i) => V.slice(i + 1).forEach(y => Q.push(["paradas", "minutos", "cambios"].map(q => { const r = T.ruta(C, x, y, q); return [r.paradas, r.cambios, r.minutos]; }))));
const J = W.atajo, L = D[3].map(n => [J.asienta([n / 2, n / 2, 0], false, 45), J.asienta(J.asienta([n / 2, n / 2, 0], false, 45), true, 45)].map(x => [x, J.tarda(x, 45)]));
return [a.veces, P.map(p => [p, H.huecos(A, p).length]), R, E, D[4].map(p => [...K.aUnCambio(p)].sort()), D[4].map(p => K.ordena(M, K.aUnCambio(p), p).slice(0, 5)), D[5].map(p => K.ordena(M, K.aUnCambio(p), p, true)[0]), Q, V.map(e => T.trozos(C, e).slice(0, -1).map(x => x.sort())), T.media(C, "Plaza", false), T.media(C, "Plaza", true), L, Object.keys(H.REGLAS).map(k => !H.REGLAS[k][1](A, P[P.length - 1])), Object.entries(D[6]).filter(([, r]) => r).map(([q, r]) => Object.keys(H.REGLAS).filter(k => !H.REGLAS[k][1](A, Object.fromEntries(H.clases(A).map((c, i) => [c, r.puesto[i]]))))) ]""", Z7.ACADEMIA, pal, Z7.METRO, [2000, 4000, 6000], ["cabalo", "móvil", "ñu"], CO7[2]["prueba"], RG)
enR = lambda P: {" ".join(c): TIEMPOS.index(r) for c, r in P.items()}; azp = Z7.suerte(29); R8 = list(RG.items())
vale("el horario de la página es el del programa", s7[0] == 20 and s7[1][0][0] == enR(PRI7) and s7[1][-1][0] == enR(FIN7) and [x[1] for x in s7[1]] == [4, 2, 1, 0] and s7[12] == [cumple(FIN7, [q]) for q in Z7.REGLAS] and s7[13] == [[k for k in Z7.REGLAS if cumple(deR(r["puesto"]), [k])] for q, r in R8 if r])
orden8 = lambda p: Z7.cerca(p)[:5]; vale("el corrector de la página es el del programa", s7[2] == {"bien": EX["bien"], "tres": EX["entre tres"], "no": EX["no se ven"]} and [tuple(x) for x in s7[3]] == [Z7.errata(azp) for _ in range(50)] and [set(x) for x in s7[4]] == [Z7.a_un_cambio(p) for p in ("cabalo", "móvil", "ñu")] and s7[5] == [orden8(p) for p in ("cabalo", "móvil", "ñu")] and s7[6] == ["adiós", "días", "oído", "médico", "ningún"])
PA = list(itertools.combinations(Z7.ESTACIONES, 2)); clave8 = {"paradas": lambda r: (r[0], r[2]), "minutos": lambda r: (r[2], r[1]), "cambios": lambda r: (r[1], r[2])}; med = lambda sin: statistics.mean(Z7.rutas(a, b, "minutos", sin)[2] for a, b in PA if "Plaza" not in (a, b))
vale("el metro de la página es el del programa", all(clave8[q](s7[7][i][j]) == clave8[q](Z7.rutas(a, b, q)) for i, (a, b) in enumerate(PA) for j, q in enumerate(clave8)) and [sorted(x) for x in s7[8]] == [sorted(CI[e]) for e in Z7.ESTACIONES])
vale("el cierre de Plaza y el atajo de la página", abs(s7[9] - med(())) < 1e-9 and abs(s7[10] - med(("Plaza",))) < 1e-9 and all([round(max(t for n, t in zip(*x) if n)) for x in s7[11][i]] == [round(tar(N, False)), round(tar(N, True))] for i, N in enumerate((2000, 4000, 6000))) and s7[11][1][1] == [[0, 0, 4000], [85, 85, 80]])
# La versión que se archiva en Zenodo
vale("la versión es la misma en los tres archivos", {*re.findall(r"^\s*version: (\S+)", lee("CITATION.cff"), re.M), js(".zenodo.json")["version"], js("package.json")["version"]} == {js("package.json")["version"]} and js(".zenodo.json")["title"] in lee("CITATION.cff"))

print("\n".join(mal) if mal else "Todo bien: " + ", ".join(f"{v} {k}" for k, v in n.items())); sys.exit(bool(mal))
