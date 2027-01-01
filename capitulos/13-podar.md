---
title: "Podar"
subtitle: ¿Para qué mirar ahí, si ya sé que no?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

Este capítulo entero es «A fondo». Si vas por la ruta base, quédate con una frase: **antes de seguir por un camino, calcula lo mejor que te puede salir; si ni así gana, déjalo**.

## Punto de partida

Sales de casa, haces cuatro recados y vuelves. Hay 24 órdenes posibles, y ya has encontrado uno de 31 km.

Estás mirando otro. Llevas tres recados, y ya van 31. Falta uno, y falta volver.

## La pregunta

Da igual lo que quede: ya no puede ganar. **¿Se puede saber antes?**

## La idea

Podar es dejar de mirar una rama entera. Hay tres motivos para hacerlo:

| Por qué se corta | Ejemplo |
|---|---|
| **No se puede** | Dos reinas que se atacan |
| **No puede ganar** | Ya llevas más kilómetros que el mejor |
| **Ya lo he visto** | El mismo recorrido, hecho del revés |

El primero es el del [capítulo anterior](12-atras.md). Este va sobre todo del segundo. Y tiene una condición: **hay que estar seguro**. Podar no es apostar.

## Construcción

### 1 · Si ya me paso

Un recorrido que lleva más kilómetros que el mejor completo no tiene arreglo, porque los kilómetros solo suben. En el programa es una línea:

```python
total = llevo + km[ruta[-1]][sitio]
if total < mejor:
    busca(ruta + [sitio], total)
```

:::{tip} Predice
Hay 65 cosas que mirar: los 24 recorridos enteros y los que están a medias. ¿Cuántas se ahorra esa línea?
:::

```{anywidget} ../widgets/poda.mjs
{"titulo":"Cuatro recados","etiqueta":"1 · Las podas","idea":"Cada fila es un recado más. Prueba las cuatro maneras de buscar, y mueve la barra para verlas paso a paso.","archivo":"datos/13/arbol.json"}
```

Diez de 65. Es poco, porque se entera tarde: cuando ya te has pasado, casi has llegado al final.

### 2 · Contar lo que falta

Mira este: casa → 1 → 2. Son 19 km, y el mejor tiene 31. Parece que aún hay sitio.

Pero quedan el 3, el 4 y volver. Al 3 se llega, **como poco**, con 5 km, que es lo que hay desde su vecino más cercano. Al 4, con 4. Y a casa, con 4.

19 + 5 + 4 + 4 = 32. Y eso si todo sale redondo. **Ni en el mejor de los casos gana.** Fuera, sin mirar los dos recorridos que empiezan así.

En el dibujo es «Contando lo que falta». Mira 37 cosas, y no 55. Se llama **ramificar y acotar** (*branch and bound*).

### 3 · Empezar por lo bueno

Para podar hace falta tener algo con lo que comparar. Cuanto mejor sea el primer recorrido que encuentres, antes cortarás los demás.

Así que conviene ser [goloso](14-goloso.md) al elegir: probar antes el sitio más cercano. Aquí, si el goloso se equivoca, no pasa nada. Solo decide **el orden**. Baja a 19.

Con cuatro recados da lo mismo. Con diez, no:

| Recados | Mirarlo todo | Si ya me paso | Con las tres ideas |
|---|---|---|---|
| 6 | 1957 | 756 | 284 |
| 8 | 109 601 | 12 420 | 1403 |
| 10 | 9 864 101 | 485 524 | **15 109** |

La respuesta es la misma en las tres columnas. No es una aproximación.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Las tres, en Python","etiqueta":"3 · Taller","idea":"Cambia las distancias. Tienen que ser las mismas a la ida y a la vuelta.","archivo":"datos/13/taller.json","ejemplos":["recados","poda","optimista"]}
```

### 4 · Contra otro

En un juego no decides tú solo. Eliges una jugada, y el otro contesta con **la que peor te viene**.

:::{tip} Predice
Hay nueve casillas tapadas. ¿Hace falta destaparlas todas para saber qué jugar?
:::

```{anywidget} ../widgets/rival.mjs
{"titulo":"Destapa lo justo","etiqueta":"4 · Contra otro","idea":"Cada número son los puntos que te llevas si él contesta eso. Averigua qué jugada te conviene.","jugadas":[{"nombre":"A","puntos":[6,3,9]},{"nombre":"B","puntos":[4,8,2]},{"nombre":"C","puntos":[8,5,7]}]}
```

Con C te aseguras un 5. Si en A aparece un 3, A queda descartada. ¿Cómo de mala es? **No lo sabes, y no te importa.** Podría ser todavía peor. Ya no la vas a jugar.

Se llama **poda alfa-beta**. En el tres en raya entero hay 549 946 posiciones que mirar. Podando así son **18 297**, y la conclusión es la misma: si los dos juegan bien, empatan.

## Conexiones

- Los recados son un problema famoso, y con cincuenta estas podas ya no bastan. Es de los [difíciles de verdad](25-dificil.md).
- La otra manera de no mirar es apuntar lo ya mirado: [no calcularlo dos veces](15-memoria.md).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"haskell","ruta":"/capitulos/pereza","texto":"Un lenguaje que no calcula nada hasta que alguien lo necesita."},{"libro":"sql","ruta":"/capitulos/rendimiento","texto":"Cómo ver cuántas filas ha mirado una consulta, y para qué."}]}
```

## La grieta

La cuenta de lo que falta era *como poco*. ¿Y si usamos lo que falta **de media**? Es más realista, y corta más.

Hemos inventado 1000 mapas de cuatro recados. Con la media, la poda se equivoca en **360**. Descarta una rama que parecía larga, y era la buena.

Puedes verlo en el taller. En «Contando lo que falta», cambia `min(x for` por `max(x for`, para contar lo peor en vez de lo mejor. Mira solo 5 cosas, rapidísimo. Y dice 36 km, cuando hay uno de 31.

**La cuenta tiene que ser optimista.** Si promete de más, miras alguna rama de sobra. Si promete de menos, tiras la mejor, y no te enteras.

## Ejercicios

1. **¿Cortas?** Llevas casa → 2 → 4, que son 23 km, y el mejor tiene 36. Lo mínimo para llegar a cada sitio es 6 al 1, 5 al 3 y 4 a casa.
2. **Al principio, nada.** En «Si ya me paso», el programa no corta ninguna rama hasta que termina el primer recorrido. ¿Por qué?
3. **Del revés.** Casa → 1 → 2 → 3 → 4 → casa mide lo mismo hecho al revés. ¿Cuántos recorridos distintos hay de verdad? ¿Cómo harías para no mirar los repetidos?
4. **Te pagan.** En un recado te regalan gasolina: llegar allí cuenta −8 km. ¿Sigue valiendo la línea `if total < mejor`?
5. **Cero.** Si la cuenta de lo que falta dijera siempre 0, ¿qué te quedaría?
6. **Empate.** La jugada A te asegura un 4. En la B, la primera respuesta que miras te deja en 4. ¿Sigues mirando B?

::::{div}
:class: afondo

7. **Lo mínimo.** Tienes 30 jugadas, y tu rival 30 respuestas a cada una. Son 900 casillas. Con mucha suerte, ¿cuántas hay que destapar?
8. **Por qué no falla.** Demuestra que, si la cuenta es optimista, la poda no corta nunca un recorrido mejor que el que ya tienes.
::::

## Solucionario

1. Sí. 23 + 6 + 5 + 4 = 38, y eso como poco. Ya no baja de 36.
2. Porque no tiene con qué comparar: el mejor empieza valiendo 999. Por eso conviene que el primero sea bueno.
3. Son 12. Una manera: mirar solo los que empiezan por un número menor que el último. De cada pareja queda uno.
4. No. Esa línea vale porque los kilómetros solo suben. Si pueden bajar, uno que ya se pasa aún puede ganar.
5. «Si ya me paso». Es la misma poda, con una cuenta tan optimista que casi no sirve.
6. No. En B te llevas 4 o menos. Como mucho empata con A.

::::{div}
:class: afondo

7. Solo 59. La primera jugada hay que mirarla entera: 30. De las otras 29 basta una casilla, si tienes la suerte de dar con una mala.
8. Imagina que queda un recorrido mejor que el tuyo. En cualquier punto de él, lo que llevas más la cuenta optimista no pasa de lo que mide entero, y eso es menos que el mejor que tienes. Solo se corta cuando lo iguala o lo pasa. Así que ese no se corta en ningún punto.
::::
