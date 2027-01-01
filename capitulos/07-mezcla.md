---
title: "Ordenar mezclando"
subtitle: ¿Y si lo parto en dos?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Dos profesores se han repartido los exámenes de un curso. Cada uno trae su montón por orden alfabético. Hay que juntarlos en uno.

Nadie los desordena para volver a empezar. Miras **el primero de cada montón**, coges el que va antes, y repites.

## La pregunta

Juntar dos montones ordenados es fácil. **¿Y si ordenar fuera solo juntar?**

## La idea

Son tres pasos:

| | Qué se hace |
|---|---|
| 1 | Partir la lista en dos |
| 2 | Ordenar cada mitad |
| 3 | Mezclar las dos mitades |

¿Y cómo se ordena cada mitad? **Igual: partiéndola en dos.** Hasta que queda un solo dato. Y uno solo ya está ordenado.

## Construcción

### 1 · Mezclar

:::{tip} Predice
Dos montones de cuatro. ¿Cuántas comparaciones harán falta, como mucho, para juntarlos?
:::

```{anywidget} ../widgets/mezcla.mjs
{"titulo":"Dos montones","etiqueta":"1 · Mezclar","idea":"Toca el que va antes de los dos de delante.","a":[2,5,8,9],"b":[1,3,4,7]}
```

Como mucho, 7. Cada comparación coloca uno para siempre, y el último pasa solo.

```python
def mezcla(a, b):
    junta = []
    i = 0
    j = 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            junta.append(a[i])
            i = i + 1
        else:
            junta.append(b[j])
            j = j + 1
    return junta + a[i:] + b[j:]
```

### 2 · Partir y volver

Con eso, ordenar se escribe en cuatro líneas:

```python
def ordena(lista):
    if len(lista) <= 1:
        return lista
    m = len(lista) // 2
    return mezcla(ordena(lista[:m]), ordena(lista[m:]))
```

`ordena` se llama a sí misma con la mitad de datos. Para eso hace falta una salida: con uno o ninguno, no hay nada que hacer.

:::{tip} Predice
Al bajar solo se parte, sin mirar los números. ¿Dónde se ordena?
:::

```{anywidget} ../widgets/niveles.mjs
{"titulo":"Bajar partiendo, subir mezclando","etiqueta":"2 · El dibujo","idea":"Cada caja es un grupo. Los verdes ya están ordenados.","archivo":"datos/07/niveles.json"}
```

Se ordena **a la vuelta**. El método se llama *mergesort*: ordenar por mezcla.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Mezclar, en Python","etiqueta":"2 · Taller","idea":"Cambia las listas. Prueba con una ya ordenada y mira cuánto se ahorra.","archivo":"datos/07/taller.json","ejemplos":["mezcla"]}
```

### 3 · Cuántas filas

Mira otra vez el dibujo. Cada fila verde cuesta menos de una comparación por dato. ¿Y cuántas filas hay? **Las veces que se puede partir en dos**, como en el [capítulo 5](05-mitades.md).

Con 8 datos son 3 filas. Con mil, 10. Con un millón, 20.

| Datos | Como las cartas, al azar | Mezclando, como mucho |
|---|---|---|
| 100 | 7921 pasos | 3284 pasos |
| 1000 | 754 246 pasos | 45 900 pasos |
| 1 000 000 | 750 004 249 996 pasos | **85 805 692 pasos** |

A diez millones de pasos por segundo, las cartas tardan casi 21 horas. Mezclando, **menos de 9 segundos**.

Esta familia no estaba en el capítulo 2. Son n datos por cada fila, y las filas son un logaritmo: se dice **n por logaritmo de n**. Está mucho más cerca de la lineal que de la cuadrática.

::::{div}
:class: afondo

### La cuenta exacta

Con n datos, los pasos son **4 por cada comparación, más 10n − 8**.

Pero cuidado con la trampa del capítulo 2. `lista[:m]` cuenta como un paso, y por dentro copia media lista. ¿Estropea la cuenta? No. En cada fila se copian tantos datos como se mezclan. Los pasos de verdad son unas cuantas veces más, siempre las mismas, y la familia no cambia.
::::

### 4 · Los empates

Una lista de clase está por orden alfabético. Ahora la quieres por nota.

:::{tip} Predice
Hay tres alumnos con un 7. ¿En qué orden saldrán? ¿Y si en el programa cambias `<=` por `<`?
:::

```{anywidget} ../widgets/empates.mjs
{"titulo":"Un solo signo","etiqueta":"4 · Los empates","idea":"La lista iba por nombre y se ordena por nota. En verde, los que siguen en orden alfabético.","clase":[["Ana",7],["Biel",5],["Carla",7],["David",9],["Eva",5],["Fran",7],["Gina",9],["Hugo",5]]}
```

Con `<=`, los que empatan se quedan como estaban. Un método así se llama **estable**, y es una suerte: para tener la clase por nota y, dentro de cada nota, por nombre, **ordenas primero por nombre y después por nota**. Al revés de como lo dices.

El `sorted` de Python es estable.

## Conexiones

- Partir, resolver cada parte y juntar sirve para mucho más que ordenar. Es el [capítulo 10](10-partir.md).
- En [Repartir](08-reparte.md) también se parte en dos, pero ahí el trabajo se hace al partir.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"sql","ruta":"/capitulos/indices","texto":"`Merge Join`: juntar dos tablas como quien junta dos montones de exámenes."},{"libro":"haskell","ruta":"/capitulos/recursion","texto":"Resolver lo mismo, pero más pequeño."}]}
```

## La grieta

Nueve segundos contra veintiuna horas. Parece que las cartas no sirven para nada. Prueba con pocos datos:

```{anywidget} ../widgets/cuando.mjs
{"titulo":"Con cuántos conviene","etiqueta":"5 · La grieta","idea":"Mueve el número de datos. Son pasos de media, con 2000 listas al azar de cada tamaño.","archivo":"datos/07/cuando.json"}
```

Hasta 26 números, **gana el lento**. Partir y juntar tiene un papeleo, y con pocos datos el papeleo es casi todo.

Por eso el `sorted` de Python [usa los dos](https://github.com/python/cpython/blob/main/Objects/listsort.txt). Con menos de 64 datos, mete cada uno en su sitio, buscando el hueco por mitades. Con más, prepara así trozos pequeños y luego los mezcla.

Y hay otra diferencia: las cartas se ordenan en el sitio. Mezclar **necesita otra lista** donde ir dejando el resultado.

**El mejor método depende de cuántos datos tienes.** «Más rápido» quiere decir «más rápido cuando hay muchos».

## Ejercicios

1. **A mano.** Mezcla [1, 4, 6] y [2, 3, 9]. ¿Cuántas comparaciones haces?
2. **Con suerte.** Dos montones de cuatro. ¿Cuál es el menor número de comparaciones posible? Pon un ejemplo.
3. **Las filas.** ¿Cuántas filas verdes hay con 16 datos? ¿Y con 100?
4. **Ya ordenada.** Con [1, 2, 3, 4, 5, 6, 7, 8], ¿cuántas comparaciones hace? ¿Y cuántas cartas correría el método del capítulo 6?
5. **Tres montones.** Hay tres montones ordenados, de 100 cada uno. Juntas dos, y el resultado con el tercero. ¿Cuántas comparaciones, como mucho?
6. **Dos criterios.** Quieres una lista de alumnos por grupo y, dentro de cada grupo, por apellido. Tienes un método estable. ¿Por qué ordenas primero?

::::{div}
:class: afondo

7. **Contar cruces.** Al mezclar, cuando coges uno del montón de la derecha, adelanta a todos los que quedan en el de la izquierda. ¿Cómo usarías eso para contar los cruces del capítulo 6 sin mirar todas las parejas?
8. **El peor caso.** Con 8 datos hay 3 filas. ¿Por qué no son 24 comparaciones como mucho, sino 17?
::::

## Solucionario

1. 5: 1 con 2, 4 con 2, 4 con 3, 4 con 9 y 6 con 9. El 9 pasa solo. Queda [1, 2, 3, 4, 6, 9].
2. 4, si un montón va entero delante del otro: [1, 2, 3, 4] y [5, 6, 7, 8].
3. Con 16, 4. Con 100, 7: partiendo 100 seis veces aún quedan grupos de 2.
4. Hace 12, en vez de las 17 del peor caso: se ahorra algo, pero poco. Las cartas no correrían ninguna.
5. 199 para los dos primeros, y 299 para juntar 200 con 100. En total, 498.
6. Por apellido. Después, por grupo. Al ordenar por grupo, los que empatan conservan el orden de apellidos.

::::{div}
:class: afondo

7. Cada vez que coges uno de la derecha, suma cuántos quedan en la izquierda: esos son sus cruces. Se cuentan todos mientras se ordena, y cuesta lo mismo que ordenar.
8. Porque en cada mezcla el último pasa sin compararse. Hay 4 mezclas en la primera fila, 2 en la segunda y 1 en la tercera: 24 − 7 = 17.
::::
