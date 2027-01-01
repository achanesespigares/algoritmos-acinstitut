def cable(pueblos, tramos):
    jefe = {pueblo: pueblo for pueblo in pueblos}
    def grupo(pueblo):
        while jefe[pueblo] != pueblo:
            pueblo = jefe[pueblo]
        return pueblo
    puestos = []
    for km, a, b in sorted(tramos):
        if grupo(a) != grupo(b):
            jefe[grupo(a)] = grupo(b)
            puestos.append((km, a, b))
    return puestos

pueblos = ["Alba", "Brisa", "Cala", "Duna", "Era", "Faro", "Gala", "Hoya"]
tramos = [(7, "Alba", "Brisa"), (8, "Alba", "Era"), (14, "Alba", "Gala"), (9, "Brisa", "Cala"),
          (10, "Brisa", "Era"), (11, "Cala", "Duna"), (12, "Cala", "Faro"), (6, "Duna", "Faro"),
          (5, "Era", "Faro"), (13, "Era", "Gala"), (15, "Faro", "Hoya"), (18, "Gala", "Hoya"),
          (16, "Duna", "Hoya")]
elegidos = cable(pueblos, tramos)
total = 0
for km, a, b in elegidos:
    total = total + km
    print(km, a, b)
print(total, "km")
