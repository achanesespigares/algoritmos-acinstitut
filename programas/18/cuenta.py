cuenta = {}
for palabra in "el perro y el gato y el loro".split():
    cuenta[palabra] = cuenta.get(palabra, 0) + 1

print(cuenta)
print(max(cuenta, key=cuenta.get))
