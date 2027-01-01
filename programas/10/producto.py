def producto(a, b):
    if a < 10 or b < 10:
        return a * b
    m = max(len(str(a)), len(str(b))) // 2
    a1, a0 = divmod(a, 10 ** m)
    b1, b0 = divmod(b, 10 ** m)
    alto = producto(a1, b1)
    bajo = producto(a0, b0)
    todo = producto(a1 + a0, b1 + b0)
    cruz = todo - alto - bajo
    return alto * 10 ** (2 * m) + cruz * 10 ** m + bajo

print(producto(47, 86))
print(producto(12345678, 87654321))
