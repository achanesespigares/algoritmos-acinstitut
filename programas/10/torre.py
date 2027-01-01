def mueve(n, desde, hasta, otra):
    if n == 0:
        return
    mueve(n - 1, desde, otra, hasta)
    print(desde, '→', hasta)
    mueve(n - 1, otra, hasta, desde)

mueve(3, 'A', 'C', 'B')
