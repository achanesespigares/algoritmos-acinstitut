for a in range(10):
    for b in range(10):
        for c in range(10):
            if a + b + c == 20 and b == 2 * a:
                print(a, b, c)
