def mete(monton, x):
    monton.append(x)
    i = len(monton) - 1
    while i > 0 and monton[i] < monton[(i - 1) // 2]:
        padre = (i - 1) // 2
        monton[i], monton[padre] = monton[padre], monton[i]
        i = padre

def saca(monton):
    primero = monton[0]
    ultimo = monton.pop()
    if monton:
        monton[0] = ultimo
        i = 0
        while 2 * i + 1 < len(monton):
            hijo = 2 * i + 1
            if hijo + 1 < len(monton) and monton[hijo + 1] < monton[hijo]:
                hijo = hijo + 1
            if monton[i] <= monton[hijo]:
                break
            monton[i], monton[hijo] = monton[hijo], monton[i]
            i = hijo
    return primero

monton = []
for dias in [9, 4, 7, 1, 8, 3]:
    mete(monton, dias)
print(monton)
print([saca(monton) for _ in range(6)])
