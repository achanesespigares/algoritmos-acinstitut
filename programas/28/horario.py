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

horario = coloca({})
if horario:
    for dia, hora in ratos:
        print(dia, hora, [" ".join(c) for c in clases if horario[c] == (dia, hora)])
else:
    print("No cabe")
