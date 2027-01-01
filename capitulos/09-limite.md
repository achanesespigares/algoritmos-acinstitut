---
title: "¿Se puede ir más deprisa?"
subtitle: ¿Hay un límite, o falta ingenio?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

Este capítulo entero es «A fondo». Si vas por la ruta base, quédate con una frase: **comparando de dos en dos no se puede ordenar mucho más deprisa que mezclando; para ganar hay que dejar de comparar**.

## Punto de partida

De las cartas a mezclar hemos pasado de 21 horas a 9 segundos. Lo natural es pensar que alguien más listo lo dejará en uno.

## La pregunta

**¿Hay un límite, o falta ingenio?**

Hay un límite. Y se puede demostrar sin mirar ningún programa, ni los que ya existen ni los que aún no ha escrito nadie.

## La idea

Ordenar es **averiguar en qué orden están**. Es el juego de adivinar del [capítulo 5](05-mitades.md), con otras preguntas:

| Adivinar un número | Ordenar |
|---|---|
| Cien números posibles | Todos los órdenes posibles |
| ¿Es mayor que 50? | ¿Va A antes que B? |
| Cada respuesta tira la mitad, como mucho | Lo mismo |

Con cuatro cartas hay 24 órdenes posibles. Cuatro preguntas de sí o no dan 2·2·2·2 = 16 respuestas distintas. **No llegan para 24.** Así que hacen falta cinco, seas quien seas.

## Construcción

### 1 · Tachar órdenes

:::{tip} Predice
¿Con cuántas comparaciones dejarás un solo orden? Contesto siempre lo que más te fastidie, sin mentir.
:::

```{anywidget} ../widgets/ordenes.mjs
{"titulo":"Veinticuatro órdenes","etiqueta":"1 · Las preguntas","idea":"Las cartas están boca abajo, y solo puedes preguntar cuál de dos va antes.","cartas":[3,4]}
```

Contra alguien que contesta así no bajas de cinco. Por cada pregunta quedan al menos la mitad: 24, 12, 6, 3, 2, 1.

### 2 · El límite

Con más cosas es la misma cuenta. Se mira cuántos órdenes hay, y **cuántas veces se pueden partir en dos**:

| Cosas | Órdenes | Como poco | Mezclando |
|---|---|---|---|
| 4 | 24 | 5 | 5 |
| 8 | 40 320 | 16 | 17 |
| 16 | unos 21 billones | 45 | 49 |
| 1000 | de 2568 cifras | 8530 | 8977 |
| 1 000 000 | de 5 565 709 cifras | 18 488 885 | **18 951 425** |

La última columna es lo que hace mezclar en el peor caso. Con un millón de datos, se pasa del límite en un 2,5 %. No queda sitio para un método de comparar que tarde la mitad. Da igual el lenguaje, el ordenador y lo buena que sea la idea.

Es raro saber algo así. De la mayoría de los problemas solo sabemos lo que tarda el mejor método **que se nos ha ocurrido**.

### 3 · Sin comparar

Ahora ordena treinta notas, del 0 al 10.

```{anywidget} ../widgets/cajones.mjs
{"titulo":"Treinta notas","etiqueta":"3 · Los cajones","idea":"Un cajón para cada nota posible. Se echan una a una, y se vacían del 0 al 10.","cuantas":30}
```

No se ha comparado ninguna nota con otra. Con un millón de notas son 2 000 027 pasos. Mezclando eran más de 85 millones.

¿Y el límite? Sigue siendo verdad. Pero era para quien **compara**. Aquí nadie pregunta «¿cuál va antes?»: cada nota dice sola cuál es su sitio.

```python
def ordena(notas):
    cajones = [0] * 11
    for nota in notas:
        cajones[nota] = cajones[nota] + 1
    salida = []
    for nota in range(11):
        salida.extend([nota] * cajones[nota])
    return salida
```

No guarda las notas: solo cuenta cuántas hay de cada una.

El truco tiene un precio. Hace falta **un cajón por cada valor posible**. Para ordenar cinco teléfonos de nueve cifras harían falta mil millones de cajones.

### 4 · Por cifras

O diez, si se hace con maña. Un número tiene cifras, y de cifras solo hay diez.

:::{tip} Predice
Se reparten por la última cifra, se recogen, y se repite con la del medio y con la primera. ¿No sería mejor empezar por la primera?
:::

```{anywidget} ../widgets/cifras.mjs
{"titulo":"Solo diez cajones","etiqueta":"4 · Por cifras","idea":"Tres cifras, tres pasadas. Cada cajón se recoge de abajo arriba.","archivo":"datos/09/cifras.json"}
```

Empezando por la última sale, y es gracias a los **empates** del [capítulo 7](07-mezcla.md). En la última pasada, el 318 y el 325 caen en el mismo cajón. Se quedan como venían, y venían bien, porque las pasadas de antes ya los habían ordenado por lo demás.

Empezando por la primera, cada pasada desharía la anterior.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Sin comparar, en Python","etiqueta":"4 · Taller","idea":"En «Por cifras», añade un número de cuatro cifras y cambia el 3 del final por un 4.","archivo":"datos/09/taller.json","ejemplos":["cajones","cifras"]}
```

## Conexiones

- Que el dato diga solo dónde va es la idea de [Ir directo](18-cajones.md).
- El juez del [capítulo 3](03-todo.md) busca fallos en un programa. Aquí se ha dicho algo de **todos los programas** a la vez.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"sage","ruta":"/capitulos/combinatoria","texto":"De cuántas maneras se pueden poner en orden n cosas."},{"libro":"c","ruta":"/capitulos/hash","texto":"Un cajón para cada cosa, aunque las cosas no sean números pequeños."}]}
```

## La grieta

El límite dice que con menos no se puede. **No dice que con eso baste.**

Con 12 cosas hay 479 001 600 órdenes. Con 29 preguntas se distinguen 536 870 912. Las cuentas salen, y sobra sitio.

Pues no. En 1965, Wells [probó con un ordenador](https://arxiv.org/abs/1108.0866) todas las maneras de preguntar, y ninguna lo consigue con 29. Hacen falta 30.

Una demostración de que algo no se puede no te dice que lo demás se pueda. Son dos preguntas distintas, y **cada una necesita su respuesta**.

## Ejercicios

1. **Con tres.** ¿Cuántos órdenes hay con 3 cartas? ¿Cuántas preguntas hacen falta? ¿Puede bastar con dos alguna vez?
2. **Con cinco.** ¿Cuál es el límite con 5 cosas? ¿Cuántas comparaciones hace mezclar, como mucho?
3. **Veinte preguntas.** En el juego de las veinte preguntas de sí o no, ¿entre cuántas cosas se puede distinguir?
4. **Edades.** ¿Ordenarías por cajones las edades de un pueblo? ¿Y los sueldos, en céntimos?
5. **Fechas.** Tienes fechas con día, mes y año, y las quieres de la más antigua a la más reciente, en tres pasadas. ¿Por qué empiezas?
6. **La balanza.** Ocho monedas iguales a la vista, y una pesa más. Con una balanza de dos platos, ¿cuántas pesadas hacen falta? Pista: una pesada tiene tres resultados.

::::{div}
:class: afondo

7. **Buscar también.** Demuestra que buscar en una lista ordenada de 1000 datos, mirando de uno en uno, no se puede hacer siempre con 9 miradas.
8. **Lo que sobra.** Con 1 048 576 datos, mezclar hace 19 922 945 comparaciones como mucho, y el límite es 19 458 756. ¿Cuántas sobran por cada dato?
::::

## Solucionario

1. Hay 6 órdenes, y hacen falta 3, porque con 2 solo se distinguen 4. Con suerte bastan dos: si A va antes que B, y B antes que C, ya está.
2. Hay 120 órdenes. Con 6 preguntas se distinguen 64, y con 7, 128: el límite es 7. Mezclar hace 8.
3. Entre 1 048 576: veinte veces el doble.
4. Las edades, sí: con unos 120 cajones sobra. Los sueldos, no: harían falta millones de cajones, casi todos vacíos.
5. Por el día. Luego por el mes, y al final por el año. Lo que más manda va lo último.
6. Dos. Con una se distinguen 3 casos, y con dos, 9, que ya llega para 8. Se ponen tres y tres: si un lado baja, está ahí; si no, en las dos que quedan. Con una pesada más se sabe cuál es.

::::{div}
:class: afondo

7. Con la primera mirada solo se puede ver un dato, el mismo siempre. Con la segunda, uno de dos, según la respuesta. Con la tercera, uno de cuatro. En 9 miradas se llega a 1 + 2 + 4 + … + 256 = 511 datos distintos. Los otros 489 no se encontrarían nunca.
8. 464 189 entre 1 048 576: menos de media comparación por dato.
::::
