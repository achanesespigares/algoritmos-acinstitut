def pareja(precios, vale):
    vistos = set()
    for precio in precios:
        if vale - precio in vistos:
            return vale - precio, precio
        vistos.add(precio)
    return None

print(pareja([14, 3, 26, 11, 8, 22, 17, 5], 28))
