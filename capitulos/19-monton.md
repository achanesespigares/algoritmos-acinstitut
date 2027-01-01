---
title: "Siempre el más urgente"
subtitle: ¿Tengo que ordenarlos todos?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Tienes mil tareas, cada una con los días que le quedan. Haces la más urgente, y mientras tanto te mandan dos más.

Ordenarlas todas sirve una vez. En cuanto llega otra, la lista ya no vale.

## La pregunta

Solo vas a hacer **la primera**. ¿Para qué quieres saber cuál es la número 437?

## La idea

Ponlas en forma de árbol, con una sola regla: **cada una es más urgente que las dos que tiene debajo**.

| Lo sabes | No lo sabes, ni falta que hace |
|---|---|
| La más urgente está **arriba del todo** | En qué orden van las de una misma fila |
| La segunda es una de las dos de debajo | Dónde está la número 437 |

Se llama **montón** (*heap*). Es un orden a medias: el justo para acertar siempre la primera.

## Construcción

### 1 · Meter y sacar

:::{tip} Predice
Sale la de arriba y queda un hueco. ¿Quién lo tapa sin que se desmonte todo?
:::

```{anywidget} ../widgets/monton.mjs
{"titulo":"El montón","etiqueta":"1 · Sube y se hunde","idea":"Mete un número o saca el primero. Después avanza con «Paso» y mira con quién se compara.","monton":[1,4,3,9,8,7],"entran":[2,6,0,5]}
```

La que entra **sube** hasta donde le toca. La que tapa el hueco **se hunde**. Las dos van por una sola rama, y el resto del montón ni se entera.

Con mil tareas hay diez filas. Con un millón, veinte.

### 2 · El programa

El árbol cabe en una lista, sin dibujar ninguna flecha. Debajo del puesto `i` están el `2i + 1` y el `2i + 2`. Encima, el `(i - 1) // 2`.

```python
def mete(monton, x):
    monton.append(x)
    i = len(monton) - 1
    while i > 0 and monton[i] < monton[(i - 1) // 2]:
        padre = (i - 1) // 2
        monton[i], monton[padre] = monton[padre], monton[i]
        i = padre
```

Sacar es lo mismo hacia abajo, eligiendo siempre la menor de las dos:

```python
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
```

```{anywidget} ../widgets/taller.mjs
{"titulo":"El montón, en Python","etiqueta":"2 · Taller","idea":"Cambia los números. Si los sacas todos, ¿en qué orden salen?","archivo":"datos/19/taller.json","ejemplos":["monton"]}
```

Salen ordenados. Para eso lo publicó J. W. J. Williams [en junio de 1964](https://xlinux.nist.gov/dads/HTML/heapSort.html): para ordenar.

En Python ya viene hecho. Está en `heapq`, y se usa con `heappush` y `heappop`.

### 3 · Cuánto se ahorra

Son comparaciones, como mucho:

| Tareas | Mirarlas todas | Meter una | Sacar la primera |
|---|---|---|---|
| 1000 | 999 | 9 | 18 |
| 1 000 000 | 999 999 | 19 | **38** |

Al sacar se hacen dos por fila: una para saber cuál de las de debajo es menor, y otra para ver si hay que cambiarse con ella.

### 4 · Los diez mejores

De un millón de notas quieres las diez más altas. Ordenarlas todas son [más de 18 millones](09-limite.md) de comparaciones.

Guarda solo diez, y pon a la más baja de ellas **en la puerta**. Quien no le gane, no entra.

```{anywidget} ../widgets/podio.mjs
{"titulo":"El portero","etiqueta":"4 · Los tres mejores","idea":"Aquí se guardan tres. Con «Predicción», di tú si la nota entra.","archivo":"datos/19/podio.json"}
```

El portero es la más baja de las que están dentro, así que va arriba del montón: siempre a mano.

```{anywidget} ../widgets/adivina.mjs
{"titulo":"Un millón de notas","etiqueta":"4 · Los diez mejores","idea":"Llegan en cualquier orden, y solo se guardan diez.","pregunta":"¿Cuántas llegan a entrar, aunque después salgan?","opciones":["Unas 125","Unas 5000","Unas 100 000","La mitad"],"acierto":0,"maximo":1000000,"barras":[{"nombre":"Llegan","n":1000000,"texto":"1 000 000"},{"nombre":"Entran","n":125,"texto":"125"}],"nota":"Las diez primeras entran siempre. La número mil solo entra si es de las diez mejores de mil: una vez de cada cien. La última, una de cada cien mil. Cada vez es más difícil, y entre todas son unas 125."}
```

Las demás se van con una sola comparación. En total es un millón y poco, y no 18.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Los diez mejores, en Python","etiqueta":"4 · Taller","idea":"Con diez mil notas al azar. Cambia el 19 por otro número y mira cuántas entran. Lo normal son unas 79.","archivo":"datos/19/taller.json","ejemplos":["diez"]}
```

::::{div}
:class: afondo

### Montarlo de golpe

Ya tienes las mil tareas delante. Meterlas de una en una, en el peor de los casos, son 7987 comparaciones.

Hay otra manera. Échalas todas en la lista, sin orden, y **hunde cada una, empezando por las de abajo**. Son menos de 2000, pase lo que pase.

¿Por qué tan pocas? Porque la mitad están abajo del todo y no se pueden hundir. Una de cada cuatro baja una fila, como mucho. Una de cada ocho, dos. Solo una puede bajar desde arriba.

Metiéndolas de una en una es al revés: la mitad entran por la fila de abajo, y son las que más camino tienen hacia arriba.

La idea es de Robert Floyd, en diciembre del mismo 1964. En Python es `heapq.heapify`.

::::

## Conexiones

- El [goloso](14-goloso.md) coge cada vez lo mejor. El montón es quien se lo pone en la mano.
- En [Ir directo](18-cajones.md) se encontraba cualquiera, pero no el primero. Aquí, el primero y ninguno más.
- El camino más corto de un mapa, en el capítulo 23, se busca con un montón.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"c","ruta":"/capitulos/arboles","texto":"Un árbol con otra regla: los menores a un lado y los mayores al otro."},{"libro":"rust","ruta":"/capitulos/propiedad","texto":"Otro «montón», que solo comparte el nombre: la memoria que se pide prestada."}]}
```

## La grieta

Te adelantan una entrega: la que era para dentro de 9 días es para hoy. Vas a la lista y cambias el 9 por un 0.

```{anywidget} ../widgets/taller.mjs
{"titulo":"La entrega adelantada","etiqueta":"La grieta","idea":"Arréglalo: en vez de cambiar el 9, mete un 0 con `heapq.heappush(tareas, 0)`.","archivo":"datos/19/taller.json","ejemplos":["cambia"]}
```

El montón sigue diciendo que lo más urgente es la de 1 día. El 0 está abajo, **y nadie lo ha subido**. Un número solo se mueve cuando entra o cuando sale.

**No se toca nada por dentro.** Lo que se hace es meter la tarea otra vez, con la fecha nueva. Cuando salga la vieja, se tira.

## Ejercicios

1. **A mano.** En un montón vacío entran 5, 3, 8 y 1, en ese orden. ¿Cómo queda la lista?
2. **¿Es un montón?** a) `[1, 3, 2, 7, 4, 9, 5]`. b) `[2, 3, 5, 4, 6, 4, 7]`.
3. **La segunda.** Si no hay dos iguales, ¿dónde puede estar la segunda más urgente? ¿Y la tercera?
4. **La última.** Hay 15 tareas distintas. ¿En cuántos puestos puede estar la menos urgente?
5. **Todas a la vez.** Las mil tareas son para el mismo día. ¿Cuántas comparaciones cuesta meter otra igual?
6. **Cien listas.** Tienes cien listas ordenadas y quieres juntarlas en una. ¿Qué metes en el montón?

::::{div}
:class: afondo

7. **Menos notas.** Llegan mil notas en cualquier orden. ¿Cuántas entran en las diez mejores, de media?
8. **La de en medio.** Llegan números sin parar y quieres saber en cada momento cuál es el de en medio. ¿Cómo lo harías con dos montones?

::::

## Solucionario

1. `[1, 3, 8, 5]`. El 3 sube por encima del 5. El 8 se queda. El 1 sube dos veces.
2. El primero sí. El segundo no: debajo del 5 hay un 4.
3. La segunda está justo debajo de la primera. La tercera, al lado de la segunda o justo debajo de ella.
4. En 8, los de la fila de abajo. En los demás tendría a alguien debajo, y serían más urgentes.
5. Una. Se compara con la de encima, no es menor, y se queda.
6. La primera de cada lista. Sacas la menor de las cien, y metes la siguiente de su lista. Es [mezclar](07-mezcla.md), con cien montones de cartas en vez de dos.

::::{div}
:class: afondo

7. Unas 56. Las diez primeras entran siempre. La número k entra si es de las diez mejores de k: 10/k. En total, 10 + 10/11 + 10/12 + … + 10/1000.
8. En uno, la mitad pequeña, con el mayor arriba. En el otro, la mitad grande, con el menor arriba. El de en medio está siempre en una de las dos puntas. Si un montón crece más de la cuenta, pasa su primero al otro.

::::
