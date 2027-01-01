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
