def maneras(n):
    if n <= 1:
        return 1
    return maneras(n - 1) + maneras(n - 2)

print(maneras(10))
