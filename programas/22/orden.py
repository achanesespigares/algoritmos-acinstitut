def orden(antes):
    hecho = []
    def pon(cosa):
        if cosa not in hecho:
            for previa in antes[cosa]:
                pon(previa)
            hecho.append(cosa)
    for cosa in antes:
        pon(cosa)
    return hecho

tortilla = {"servir": ["cuajar", "poner la mesa"],
            "cuajar": ["mezclar"],
            "mezclar": ["freír", "batir los huevos"],
            "freír": ["cortar", "calentar el aceite"],
            "cortar": ["pelar"],
            "pelar": [], "batir los huevos": [],
            "calentar el aceite": [], "poner la mesa": []}
print(orden(tortilla))
