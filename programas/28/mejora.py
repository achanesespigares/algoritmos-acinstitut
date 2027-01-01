grupos = ["1.º", "2.º", "3.º", "4.º", "5.º"]
materias = ["Mates", "Física", "Lengua", "Inglés"]
dias = ["lunes", "martes", "miércoles"]
horas = [16, 17, 18, 19]
aulas = 2
nunca = {"Mates": ["miércoles"], "Física": ["martes"],
         "Lengua": [18, 19], "Inglés": ["lunes"]}

clases = [(g, m) for g in grupos for m in materias]
ratos = [(d, h) for d in dias for h in horas]

def sitios(clase, puesto):
    grupo, materia = clase
    libres = []
    for dia, hora in ratos:
        if dia in nunca[materia] or hora in nunca[materia]:
            continue
        ahora = [c for c in puesto if puesto[c] == (dia, hora)]
        chocan = [c for c in ahora if c[0] == grupo or c[1] == materia]
        if len(ahora) < aulas and not chocan:
            libres.append((dia, hora))
    return libres

def coloca(puesto):
    faltan = [c for c in clases if c not in puesto]
    if not faltan:
        return puesto
    clase = min(faltan, key=lambda c: len(sitios(c, puesto)))
    for rato in sitios(clase, puesto):
        sale = coloca({**puesto, clase: rato})
        if sale:
            return sale
    return None

def huecos(puesto):
    total = 0
    for quien in grupos + materias:
        for dia in dias:
            tarde = [puesto[c][1] for c in puesto if quien in c and puesto[c][0] == dia]
            if tarde:
                total = total + max(tarde) - min(tarde) + 1 - len(tarde)
    return total

def cambios(puesto):
    salen = []
    for a in clases:
        sin_a = {c: puesto[c] for c in clases if c != a}
        for rato in sitios(a, sin_a):
            salen.append({**sin_a, a: rato})
        for b in clases[clases.index(a) + 1:]:
            sin_dos = {c: sin_a[c] for c in sin_a if c != b}
            if puesto[b] in sitios(a, sin_dos) and puesto[a] in sitios(b, sin_dos):
                salen.append({**sin_dos, a: puesto[b], b: puesto[a]})
    return salen

horario = coloca({})
print("Huecos:", huecos(horario))
while True:
    mejor = min(cambios(horario), key=huecos)
    if huecos(mejor) >= huecos(horario):
        break
    horario = mejor
    print("Con un cambio:", huecos(horario))
for dia, hora in ratos:
    print(dia, hora, [" ".join(c) for c in clases if horario[c] == (dia, hora)])
