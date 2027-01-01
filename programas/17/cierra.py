pareja = {")": "(", "]": "[", "}": "{"}

def bien(texto):
    pila = []
    for letra in texto:
        if letra in "([{":
            pila.append(letra)
        elif letra in ")]}":
            if not pila or pila.pop() != pareja[letra]:
                return False
    return not pila

print(bien("f(x[2])"))
print(bien("([)]"))
