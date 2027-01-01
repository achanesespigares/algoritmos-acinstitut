sabe = {}

def maneras(n):
    if n <= 1:
        return 1
    if n not in sabe:
        sabe[n] = maneras(n - 1) + maneras(n - 2)
    return sabe[n]

print(maneras(10))
print(maneras(100))
