---
title: "Que decida el azar"
subtitle: ¿Y si lo echo a suertes?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

Este capítulo entero es «A fondo». Si vas por la ruta base, quédate con una frase: **el azar puede fallar, pero si sabes cuánto falla, repites hasta que dé igual**.

## Punto de partida

Para saber si la sopa está sosa no te la bebes entera. Pruebas una cucharada.

Pero antes, **remueves**. Si toda la sal está en el fondo, la cucharada de arriba te engaña.

Remover es echarlo a suertes: que cualquier gota pueda acabar en la cuchara.

## La pregunta

**¿Cuándo conviene que decida el azar? ¿Y cuánto te puedes fiar?**

## La idea

Hay dos maneras de usarlo:

| Lo que cambia | Lo que no | Ejemplo |
|---|---|---|
| **Cuánto tarda** | Siempre acierta | [Ordenar repartiendo](08-reparte.md) |
| **Si acierta** | Siempre tarda poco | Saber si un número es primo |

La segunda asusta. Pero imagina que cada intento se equivoca, como mucho, una de cada cuatro veces. Repites veinte veces. **Que se equivoquen todos pasa, como mucho, una vez de cada billón.**

## Construcción

### 1 · Los testigos

¿Es primo el 91? Puedes ir dividiendo. Con uno de 39 cifras no acabarías nunca.

Otra idea: elige un número más pequeño, **un testigo**, y haz con los dos una cuenta de potencias. Si el número es primo, la cuenta solo puede acabar de una manera. Si acaba de otra, el testigo lo ha delatado.

:::{tip} Predice
91 es 7 × 13. De los 88 testigos posibles, ¿cuántos lo delatan?
:::

```{anywidget} ../widgets/testigos.mjs
{"titulo":"¿Es primo?","etiqueta":"1 · Los testigos","idea":"Cada casilla es un testigo. Pregunta a uno al azar, o toca el que quieras.","numeros":[91,97,561]}
```

Al 91 lo delatan 72 de 88. Al 561, 550 de 558. Al 97, ninguno: es primo.

Si un testigo habla, no hay duda. Si calla, puede que no se haya dado cuenta. Pero está demostrado que, cuando el número no es primo, **callan como mucho uno de cada cuatro**.

### 2 · Veinte testigos

| Testigos que callan | Uno que no es primo se cuela, como mucho |
|---|---|
| 1 | 1 vez de cada 4 |
| 5 | 1 de cada 1024 |
| 10 | 1 de cada 1 048 576 |
| 20 | **1 de cada billón** |

```python
def parece_primo(n, testigos=20):
    for _ in range(testigos):
        if delata(randrange(2, n - 1), n):
            return False
    return True
```

```{anywidget} ../widgets/taller.mjs
{"titulo":"Un número de 39 cifras","etiqueta":"2 · Taller","idea":"`2 ** 127 - 1` parece primo, y `2 ** 127 + 1` no lo es. Prueba con otros.","archivo":"datos/27/taller.json","ejemplos":["primo"]}
```

Los dos juntos son 829 pasos. Buscar un divisor uno a uno serían 13 trillones de divisiones.

Así se eligen los primos de las claves de internet. Hay [una norma](https://csrc.nist.gov/pubs/fips/186-5/final) que dice cuántos testigos hay que preguntar.

### 3 · Salir del hoyo

En [Casi lo mejor](26-casi.md), la bola se quedaba en el primer hoyo. Dale empujones: al principio fuertes, y cada vez más flojos.

```{anywidget} ../widgets/hoyos.mjs
{"titulo":"La bola, con empujones","etiqueta":"3 · Empujones","idea":"El mismo terreno. Suéltala varias veces, con empujones y sin ellos.","alturas":[66,54,40,31,29,35,46,58,66,67,62,53,46,43,46,54,62,66,64,53,38,23,14,12,19,30,42,50,52,48,42,39,40,48,60,71,78,77,68,54],"empuja":true}
```

Sin empujones llegaba al fondo desde 10 de los 40 sitios. Con ellos llega unas siete de cada diez veces.

Con los recados se hace igual. Prueba un cambio a suertes. Si mejora, adelante. Si empeora un poco, **a veces también**: al principio, bastantes veces, y al final, casi nunca.

Es lo que hace un herrero: calentar, y enfriar despacio. Se llama **recocido** (*simulated annealing*).

```{anywidget} ../widgets/recados.mjs
{"titulo":"Cincuenta recados, con azar","etiqueta":"3 · El recocido","idea":"Empieza por donde quieras, descruza, y después pulsa «Con azar».","sitios":[[45,23],[54,87],[10,13],[72,16],[50,78],[11,68],[31,8],[15,59],[57,12],[34,15],[74,58],[11,76],[19,32],[84,84],[78,11],[77,78],[41,57],[22,73],[43,75],[91,27],[28,51],[95,12],[83,30],[67,91],[50,42],[35,27],[93,35],[67,47],[61,40],[57,25],[66,57],[9,89],[77,44],[47,92],[67,78],[77,91],[95,53],[89,48],[82,18],[31,40],[54,54],[25,61],[59,74],[39,94],[14,26],[4,22],[20,92],[91,75],[85,55],[18,47]],"mejor":575,"azar":true}
```

Descruzar mil órdenes al azar no dio ni una vez con el de 575. Con azar sale **59 de cada 100 veces**.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Los dieciséis, con azar","etiqueta":"3 · Taller","idea":"Descruzando salían 390 km. Mira cuánto sale ahora, y quita la línea de seed.","archivo":"datos/27/taller.json","ejemplos":["templa"]}
```

## Conexiones

- Al [repartir](08-reparte.md), el azar servía para que no hubiera listas malas. Aquí sirve para no quedarse atascado.
- Con `seed(27)` el azar sale siempre igual. Así este libro te enseña un resultado, y tú lo repites. Para un sorteo o una contraseña es justo lo que no quieres.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"sage","ruta":"/capitulos/primos","texto":"El 561 se hace pasar por primo. Y cómo se demuestra, en vez de apostar."},{"libro":"r","ruta":"/capitulos/simulacion","texto":"Repetir algo muchas veces para saber qué suele pasar."}]}
```

## La grieta

Para barajar tres cartas, cambia la primera por una cualquiera. Después la segunda por una cualquiera. Después la tercera. Todo al azar. ¿Están bien barajadas?

```{anywidget} ../widgets/baraja.mjs
{"titulo":"Tres cartas","etiqueta":"La grieta","idea":"Baraja diez mil veces de cada manera, y compara."}
```

Hay 3 × 3 × 3 = 27 sorteos, todos igual de probables, y seis órdenes. **27 no se puede repartir entre 6.** Tres órdenes salen en 5 sorteos, y los otros tres, en 4.

El arreglo es pequeño: cada carta se cambia solo con las que aún no tienen sitio. Son 3 × 2 × 1 = 6 sorteos, uno para cada orden.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Los sorteos, uno a uno","etiqueta":"La grieta · Taller","idea":"Cada lista dice con qué huecos se puede cambiar cada carta.","archivo":"datos/27/taller.json","ejemplos":["baraja"]}
```

**Que algo sea al azar no quiere decir que sea justo.** Hay que contarlo.

## Ejercicios

1. **Cinco callan.** Preguntas a cinco testigos, y todos callan. ¿Es primo?
2. **El décimo habla.** Nueve callan, y el décimo lo delata. ¿Qué haces?
3. **¿De cuál es?** ¿Cambia lo que tarda, o puede fallar? a) Mirar fichas al azar hasta dar con la de Eva. b) Preguntar a mil personas cuál es su sopa favorita, para saber la de todo el país.
4. **El sorteo.** Un instituto sortea una plaza con un programa que empieza por `seed(27)`. ¿Qué problema hay?
5. **Sin calor.** En los recados, ¿qué pasa si no aceptas nunca un cambio que empeora?
6. **Cuatro cartas.** Cambiando cada una por una cualquiera, ¿cuántos sorteos hay? ¿Pueden salir iguales los 24 órdenes?

::::{div}
:class: afondo

7. **Uno de la fila.** Va pasando gente por una puerta, y no sabes cuánta. Quieres elegir a una persona al azar, y solo te puedes acordar de una. ¿Cómo lo haces?
8. **La moneda trucada.** Una moneda saca más caras que cruces, y no sabes cuántas más. ¿Cómo echas con ella algo a suertes, y que sea justo?

::::

## Solucionario

1. Casi seguro. Uno que no es primo engaña a cinco seguidos, como mucho, 1 vez de cada 1024.
2. No preguntar más. No es primo, y los nueve que callaron no cambian nada.
3. En la a cambia lo que tarda: al final, la encuentra. La b tarda siempre lo mismo, y puede fallar un poco.
4. Que el azar sale siempre igual. Quien lea el programa sabe quién va a ganar.
5. Que vuelve a ser descruzar, pero a ciegas. Se queda en el primer hoyo.
6. Hay 4 × 4 × 4 × 4 = 256. Entre 24 no da justo, así que no pueden.

::::{div}
:class: afondo

7. Te quedas con la primera. La segunda la cambias con probabilidad 1/2, la tercera con 1/3, y así. Al final, todas han tenido la misma.
8. Tírala dos veces. Cara y cruz vale «sí», y cruz y cara, «no». Si salen iguales, repite. Las dos parejas son igual de probables, esté como esté la moneda.

::::
