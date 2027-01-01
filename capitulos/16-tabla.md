---
title: "Rellenar la tabla"
subtitle: ¿Qué meto en la mochila?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

Este capítulo entero es «A fondo». Si vas por la ruta base, quédate con una frase: **si sabes qué preguntas vas a necesitar, contéstalas en orden, de la más pequeña a la más grande, y cada una saldrá de las anteriores**.

## Punto de partida

Es la mochila del [capítulo 14](14-goloso.md), un poco más llena. Caben 10 kg. Hay una cámara de 6 kg que vale 30 €, dos libros de 5 kg que valen 24 € cada uno, y una botella de agua de 2 kg que vale 7 €.

El goloso coge lo más caro: la cámara. Le quedan 4 kg, y mete el agua. Son 37 €.

## La pregunta

Los dos libros pesan 10 kg justos y valen 48 €. **¿Cómo se encuentra lo mejor sin probar todos los grupos?**

## La idea

Coge la última cosa de la lista. O se queda fuera, o va dentro. No hay más.

| La última cosa | Lo más que te llevas |
|---|---|
| **Se queda fuera** | Lo mismo que sin contar con ella |
| **Va dentro** | Lo que vale, más lo mejor que cabía **en el hueco que deja** |

Las dos salidas son la misma pregunta, con una cosa menos. Y las preguntas se repiten. Podrías apuntarlas en una [libreta](15-memoria.md).

Pero aquí ya sabes cuáles son todas: cada cosa, con cada peso. **Así que dibuja la tabla y rellénala.**

## Construcción

### 1 · Casilla a casilla

:::{tip} Predice
Rellena las dos primeras filas. En la del otro libro, ¿cuál será la primera casilla que cambie?
:::

```{anywidget} ../widgets/mochila.mjs
{"titulo":"La tabla de la mochila","etiqueta":"1 · La tabla","idea":"Cada columna es un peso. Rellena de arriba abajo, y toca una casilla para ver de dónde sale.","archivo":"datos/16/mochila.json"}
```

Cada casilla mira **solo dos** de la fila de arriba: la que tiene justo encima, y la que queda a la izquierda a tantos kilos como pesa la cosa.

La última dice cuánto: 48 €. Para saber **qué** llevas, se vuelve hacia atrás. Si el número cambia de una fila a otra, esa cosa va dentro.

### 2 · El programa

```python
def mochila(cosas, cabe):
    tabla = [[0] * (cabe + 1)]
    for nombre, pesa, vale in cosas:
        arriba = tabla[-1]
        fila = []
        for k in range(cabe + 1):
            mejor = arriba[k]
            if pesa <= k:
                mejor = max(mejor, arriba[k - pesa] + vale)
            fila.append(mejor)
        tabla.append(fila)
    return tabla
```

No se llama a sí mismo. No hay libreta ni preguntas. Cuando llega a una casilla, lo que necesita **ya está escrito**.

| Cosas, en 100 kg | Todos los grupos | Casillas de la tabla |
|---|---|---|
| 10 | 1024 | 1010 |
| 20 | 1 048 576 | 2020 |
| 40 | 1 099 511 627 776 | **4040** |

A esto se le llama **programación dinámica**, y el nombre no ayuda. Se lo puso Richard Bellman hacia 1950. [Contaba en sus memorias](https://web.cs.miami.edu/home/odelia/teaching/csc317_fall19/syllabus/dy_birth.pdf) que buscaba uno que no sonara a matemáticas, porque al secretario de Defensa de Estados Unidos le daba rabia la palabra «investigación».

### 3 · Con una sola fila

Cada fila solo mira la de encima. ¿Para qué guardar las demás? Se puede usar una sola, y escribir encima:

```python
def mochila(cosas, cabe):
    fila = [0] * (cabe + 1)
    for nombre, pesa, vale in cosas:
        for k in reversed(range(pesa, cabe + 1)):
            fila[k] = max(fila[k], fila[k - pesa] + vale)
    return fila[cabe]
```

:::{tip} Predice
¿Por qué va de derecha a izquierda? ¿Qué pasará si quitas `reversed`?
:::

```{anywidget} ../widgets/taller.mjs
{"titulo":"La mochila, en Python","etiqueta":"3 · Taller","idea":"En «Una sola fila», borra el otro libro de la lista. Sale 37. Ahora quita `reversed` y vuelve a ejecutar.","archivo":"datos/16/taller.json","ejemplos":["mochila","fila"]}
```

Sale **48**. Ha metido **el mismo libro dos veces**.

De izquierda a derecha, cuando llega a los 10 kg, la casilla de los 5 kg ya está cambiada: ya lleva el libro. De derecha a izquierda, todavía no.

Y no siempre es un fallo. Con las monedas, repetir es justo lo que quieres.

### 4 · Dos palabras

Escribes «murciélago» y se te va el dedo. ¿Cómo sabe el móvil qué querías poner? Mide **cuántos cambios** hay hasta cada palabra que conoce, y propone las que están cerca.

Un cambio es meter una letra, quitarla o cambiarla por otra. Contar los menos posibles parece un lío. Pero mira solo la última letra de cada palabra:

- Si son iguales, sale gratis. Queda el mismo problema sin esa letra.
- Si no, es un cambio, más lo mejor de tres preguntas más pequeñas.

```{anywidget} ../widgets/palabras.mjs
{"titulo":"De una palabra a otra","etiqueta":"4 · Dos palabras","idea":"Escribe las que quieras. El camino marcado dice qué letras cambian, entran o salen.","a":"vaca","b":"barca"}
```

```{anywidget} ../widgets/taller.mjs
{"titulo":"Los cambios, en Python","etiqueta":"4 · Taller","idea":"Busca dos palabras de las mismas letras que estén a tres cambios.","archivo":"datos/16/taller.json","ejemplos":["palabras"]}
```

Con esta idea se hace un [corrector ortográfico](29-corrector.md) entero, en el capítulo 29.

## Conexiones

- La [libreta](15-memoria.md) va de la pregunta grande a las pequeñas, y solo contesta las que hacen falta. La tabla va al revés, y las contesta todas.
- Las [calles](15-memoria.md) del capítulo 15 ya eran una tabla. Solo faltaba decirlo.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"git","ruta":"/capitulos/zonas","texto":"`git diff`: lo que ha entrado y lo que ha salido entre dos versiones de un archivo."},{"libro":"r","ruta":"/capitulos/rendimiento","texto":"El mismo trabajo repetido, y cómo se deja de repetir."}]}
```

## La grieta

Pesas las cosas mejor. La cámara no pesa 6 kg, pesa 6043 gramos. Y en la mochila caben 10 000.

La tabla tenía 11 columnas. Ahora tiene **10 001**. Las cosas son las mismas cuatro, y los grupos, 16. Habrías acabado antes probándolos todos.

La tabla no crece solo con cuántas cosas hay. Crece con **lo grandes que son los números**. Con cuarenta cosas y pesos en kilos es una maravilla. Con pesos de veinte cifras, no cabe en ningún ordenador.

Nadie conoce una manera que sea siempre rápida, pesen lo que pesen. Es uno de los [problemas difíciles de verdad](25-dificil.md).

## Ejercicios

1. **Siete kilos.** Mira la tabla acabada. Si solo caben 7 kg, ¿cuánto te llevas? ¿Qué cosas son?
2. **Otro goloso.** Este coge primero lo que más vale **por kilo**. ¿Acierta con esta mochila?
3. **Dos letras al revés.** ¿Cuántos cambios hay de «examen» a «exmaen»? ¿Te parece justo?
4. **Una tabla de monedas.** Con monedas de 1, 3 y 4, rellena una fila con las mínimas que hacen falta para dar 1, 2, 3, 4, 5 y 6.
5. **¿Cuándo no?** Con cuatro cosas, ¿hasta cuántas columnas compensa la tabla frente a probar todos los grupos, si cada casilla cuesta lo mismo que un grupo?
6. **¿Qué se pierde?** Con una sola fila sabes que te llevas 48 €. ¿Sabes qué llevas?

::::{div}
:class: afondo

7. **El orden.** En la tabla de las palabras, ¿puedes rellenar por columnas en vez de por filas? ¿Y empezando por abajo a la derecha?
8. **El reparto.** Las cinco cajas del [capítulo 3](03-todo.md) pesan 8, 7, 6, 5 y 4 kg. ¿Cómo usarías la mochila para repartirlas entre dos coches lo más igual posible?
::::

## Solucionario

1. 31 €: un libro y el agua.
2. No. La cámara sale a 5 € por kilo, y los libros, a 4,80 €. Coge la cámara y el agua: 37 €.
3. Dos. Para quien teclea es un solo despiste. Por eso muchos correctores cuentan como un cambio el intercambio de dos letras vecinas.
4. 1, 2, 1, 1, 2 y 2. Cada una es 1 más la menor de las que quedan al quitar una moneda.
5. Hasta 4. Con cuatro filas de cuatro columnas ya son 16 casillas, las mismas que grupos. Con más columnas, sale peor.
6. No. Para volver atrás hacían falta todas las filas. Has ahorrado memoria y has perdido el camino.

::::{div}
:class: afondo

7. Por columnas, sí: cada casilla necesita la de encima, la de la izquierda y la de la diagonal, y las tres están ya escritas. Empezando por el final, no: no habría nada escrito.
8. Pesan 30 kg en total. Haz una mochila de 15 kg en la que cada caja valga lo que pesa. Lo más que cabe son 15, así que el reparto perfecto existe: 15 y 15.
::::
