from random import randrange, seed

seed(27)    # quita esta línea, y los testigos serán otros

def delata(testigo, n):
    resto, mitades = n - 1, 0
    while resto % 2 == 0:
        resto, mitades = resto // 2, mitades + 1
    x = pow(testigo, resto, n)
    if x == 1 or x == n - 1:
        return False
    for _ in range(mitades - 1):
        x = x * x % n
        if x == n - 1:
            return False
    return True

def parece_primo(n, testigos=20):
    for _ in range(testigos):
        if delata(randrange(2, n - 1), n):
            return False
    return True

print(parece_primo(2 ** 127 - 1))
print(parece_primo(2 ** 127 + 1))
