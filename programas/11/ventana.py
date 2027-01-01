def mejor_semana(km, dias):
    suma = sum(km[:dias])
    mejor = suma
    for i in range(dias, len(km)):
        suma = suma + km[i] - km[i - dias]
        mejor = max(mejor, suma)
    return mejor

km = [5, 2, 0, 7, 4, 9, 3, 6, 1, 8, 5, 5, 0, 10, 4, 3, 7, 9, 2, 6, 8, 1, 4, 0, 6, 3, 5, 2]
print(mejor_semana(km, 7))
