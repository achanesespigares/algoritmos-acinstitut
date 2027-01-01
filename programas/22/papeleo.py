def orden(antes):
    hecho = []
    vistos = set()
    def pon(papel):
        if papel not in vistos:
            vistos.add(papel)
            for previo in antes[papel]:
                pon(previo)
            hecho.append(papel)
    for papel in antes:
        pon(papel)
    return hecho

papeles = {"cuenta": ["contrato"], "contrato": ["padrón"], "padrón": ["alquiler"], "alquiler": ["cuenta"]}
print(orden(papeles))
