---
title: "No calcularlo dos veces"
subtitle: ¿Esto no lo había contestado ya?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Una escalera de diez peldaños. La puedes subir de uno en uno o de dos en dos, mezclando como quieras. ¿De cuántas maneras?

Con tres peldaños son tres: 1+1+1, 1+2 y 2+1. Con diez ya no apetece escribirlas.

## La pregunta

El último paso fue de uno o fue de dos. Así que vienes del noveno o vienes del octavo. **Si supieras las maneras de subir 9 y las de subir 8, solo tendrías que sumarlas.**

¿Y quién te dice esas dos?

## La idea

| Pregunta | Se contesta con |
|---|---|
| ¿Maneras de subir 10? | Las de 9 más las de 8 |
| ¿Maneras de subir 9? | Las de 8 más las de 7 |
| ¿Maneras de subir 8? | Las de 7 más las de 6 |

Es [partir y juntar](10-partir.md). Pero fíjate en el 8: **lo preguntan dos**. Y el 7, y el 6.

Cuando una pregunta se repite, se contesta una vez y **se apunta**.

## Construcción

### 1 · El árbol

```python
def maneras(n):
    if n <= 1:
        return 1
    return maneras(n - 1) + maneras(n - 2)
```

:::{tip} Predice
Para subir 5 peldaños, ¿cuántas veces se preguntará por el 2?
:::

```{anywidget} ../widgets/escalera.mjs
{"titulo":"Quién pregunta qué","etiqueta":"1 · El árbol","idea":"Cada círculo es una pregunta. Toca uno para ver dónde más se pregunta lo mismo. Luego prueba «Apuntando».","tallas":[4,5,6]}
```

Con seis peldaños son 25 preguntas, y **solo hay siete distintas**: del 0 al 6. El programa no es tonto. Es que no se acuerda de nada.

### 2 · La libreta

```python
sabe = {}

def maneras(n):
    if n <= 1:
        return 1
    if n not in sabe:
        sabe[n] = maneras(n - 1) + maneras(n - 2)
    return sabe[n]
```

Una libreta y una línea: si no lo sabe, lo calcula y lo apunta. Si lo sabe, lo lee.

| Peldaños | Sin apuntar | Apuntando |
|---|---|---|
| 10 | 354 pasos | 63 pasos |
| 20 | 43 782 pasos | 133 pasos |
| 30 | 5 385 074 pasos | 203 pasos |
| 40 | 662 320 562 pasos | **273 pasos** |

Cada diez peldaños, la primera columna se multiplica por más de cien. La segunda sube 70.

Se llama **memoización**. En Python viene hecha: escribe `@cache` encima de la función, y antes `from functools import cache`.

```{anywidget} ../widgets/taller.mjs
{"titulo":"La libreta, en Python","etiqueta":"2 · Taller","idea":"Sube a 25 peldaños en los dos y compara los pasos.","archivo":"datos/15/taller.json","ejemplos":["escalera","apuntada"]}
```

### 3 · Las monedas del capítulo 14

¿Te acuerdas de [probar todas las maneras de dar cambio](14-goloso.md)? No fallaba nunca, y para dar 40 necesitaba 26 755 280 398 pasos.

El programa pregunta «¿cuál es el mejor cambio de 12?» muchísimas veces. Y solo hay 41 preguntas posibles: de 0 a 40.

Con la libreta son **1023 pasos**. La misma idea, la misma respuesta y las mismas monedas. También acierta con las de 1, 3 y 4, donde el goloso fallaba. (El taller dirá 1027, porque cuenta también las cuatro líneas de fuera de la función.)

```{anywidget} ../widgets/taller.mjs
{"titulo":"El mejor cambio, apuntando","etiqueta":"3 · Taller","idea":"Cambia las monedas por `[4, 3, 1]` y da 6. El goloso gastaba tres.","archivo":"datos/15/taller.json","ejemplos":["monedas"]}
```

### 4 · Las calles

Vas de casa al instituto por una cuadrícula, siempre hacia la derecha o hacia abajo. ¿Cuántos caminos hay? A cada esquina llegas desde arriba o desde la izquierda. Es la escalera otra vez, con dos números.

```{anywidget} ../widgets/calles.mjs
{"titulo":"De casa al instituto","etiqueta":"4 · Las calles","idea":"El número de cada esquina son las maneras de llegar a ella. Corta calles y mira cómo cambian.","filas":5,"columnas":6,"obras":[[1,2],[3,4]]}
```

No hay que dibujar ni un camino. Hay 30 esquinas, y cada una es una suma.

::::{div}
:class: afondo

### Cuánto va a costar

Antes de programar nada, puedes saber lo que costará con la libreta:

> **Preguntas distintas × lo que cuesta contestar una**, si las demás ya se saben.

- La escalera de n peldaños: n preguntas, y cada una es una suma.
- Las monedas para dar n: n preguntas, y en cada una se prueban todas las monedas.
- Las calles: tantas preguntas como esquinas.

Si las preguntas distintas son pocas, vale la pena. Si cada una sale una sola vez, la libreta no sirve de nada: es lo que pasa con [los dos trozos de mezclar](07-mezcla.md).
::::

## Conexiones

- Partir y juntar no necesita libreta cuando los trozos son distintos. Si se repiten, sí.
- La libreta es un diccionario: encuentra la página sin pasar las demás. Lo explica [Ir directo](18-cajones.md).
- ¿Y si rellenas la libreta en orden, de la primera pregunta a la última? Es el [capítulo siguiente](16-tabla.md).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"julia","ruta":"/capitulos/rendimiento","texto":"La libreta, con los tiempos medidos."},{"libro":"haskell","ruta":"/capitulos/infinitas","texto":"Una lista infinita que se acuerda de lo que ya ha calculado."},{"libro":"docker","ruta":"/capitulos/capas","texto":"La misma idea al construir una imagen: lo que no ha cambiado no se repite."}]}
```

## La grieta

Ponle una regla a la escalera: **no puedes dar dos saltos de dos seguidos**. Ahora hay que saber si el salto anterior fue doble:

```python
def maneras(n, doble):
    if n < 0:
        return 0
    if n == 0:
        return 1
    if n not in sabe:
        if doble:
            sabe[n] = maneras(n - 1, False)
        else:
            sabe[n] = maneras(n - 1, False) + maneras(n - 2, True)
    return sabe[n]
```

Con diez peldaños dice **89**. Las mismas que sin la regla. La respuesta buena es **41**.

La libreta dice «6 peldaños: tantas». No dice si venías de un salto doble. Y la respuesta depende de eso. Estás leyendo la contestación a **otra pregunta**.

Se arregla apuntando la pregunta entera: `sabe[n, doble]`. Antes de usar una libreta, hazte esta: **¿de qué depende la respuesta? Todo eso tiene que estar escrito al lado.**

## Ejercicios

1. **A mano.** ¿De cuántas maneras se suben 4 peldaños? ¿Y 5? ¿Y 6?
2. **Con más piernas.** Ahora también puedes subir de tres en tres. ¿Cuántas maneras hay con 5 peldaños?
3. **La libreta.** Para subir 100 peldaños, ¿cuántas respuestas acaban apuntadas?
4. **Sin obras.** En una cuadrícula de 3 por 3 esquinas, ¿cuántos caminos hay de una punta a la otra? ¿Y en la del dibujo, si quitas las obras?
5. **¿Se puede apuntar?** a) El precio de un libro con el IVA. b) Lo que sale al tirar un dado. c) Qué hora es.
6. **Seis peldaños, sin dos dobles seguidos.** ¿Cuántas maneras hay?

::::{div}
:class: afondo

7. **Las dos cosas.** En la grieta, con n peldaños, ¿cuántas preguntas distintas hay si apuntas también si el salto anterior fue doble?
8. **Tres mil.** Pide `maneras(3000)` apuntando. Python se queja, y no es por lento. ¿Qué dice? ¿Cómo lo evitarías?
::::

## Solucionario

1. 5, 8 y 13. Cada una es la suma de las dos anteriores.
2. Hay 13. Con 2 peldaños son 2, con 3 son 4, con 4 son 7, y 2 + 4 + 7 = 13.
3. 99: de la de 2 a la de 100. Las de 0 y 1 salen solas.
4. Hay 6. Y en la del dibujo, 126.
5. Solo la primera. Con el mismo libro y el mismo IVA sale siempre lo mismo. El dado y la hora cambian aunque preguntes igual.
6. Hay 9. Son 13 en total, y hay cuatro con dos dobles seguidos: 2+2+2, 2+2+1+1, 1+2+2+1 y 1+1+2+2.

::::{div}
:class: afondo

7. Como mucho 2n: cada peldaño, con doble o sin doble. Sigue siendo poquísimo.
8. `RecursionError`. Para contestar la de 3000 pregunta por la de 2999, y esa por la de 2998. Son miles de llamadas esperando unas a otras, y Python para a las mil. Pídelas en orden: la 500, la 1000, la 1500… Cuando llegues a la última, la libreta ya sabe casi todo.
::::
