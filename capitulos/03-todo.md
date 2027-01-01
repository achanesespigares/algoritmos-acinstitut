---
title: "Probarlo todo"
subtitle: ¿Y si miro todos los casos, y ya está?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Se te ha olvidado la clave de la maleta. Son tres cifras. Solo recuerdas dos cosas: que **sumaban 20** y que **la del medio era el doble de la primera**.

Puedes ponerte a pensar. O puedes ir mirando: 000, 001, 002… Es aburrido, y no falla.

## La pregunta

Un ordenador no se aburre. **¿Por qué no probarlo siempre todo?**

## La idea

Probarlo todo tiene tres piezas, y siempre son las mismas:

| Con la maleta | En un programa |
|---|---|
| Ir de la 000 a la 999, sin saltarte ninguna | **Fabricar** todos los casos |
| Ver si suma 20 y si cuadra la del medio | **Comprobar** cada uno |
| Apuntar las que valen | **Quedarte** con las buenas, o con la mejor |

Se le llama **fuerza bruta**. Suena mal, y es el mejor punto de partida que hay: **si has fabricado todos los casos, no se te puede escapar la respuesta.**

## Construcción

### 1 · La maleta

:::{tip} Predice
De mil claves, ¿cuántas suman 20? ¿Cuántas quedarán con las dos pistas?
:::

```{anywidget} ../widgets/candado.mjs
{"titulo":"Mil claves","etiqueta":"1 · La maleta","idea":"Cada casilla es una clave, de la 000 a la 999. Pon y quita pistas.","pistas":["suma20","doble","distintas"]}
```

El programa es tan corto como la idea. Un `for` por cifra:

```python
for a in range(10):
    for b in range(10):
        for c in range(10):
            if a + b + c == 20 and b == 2 * a:
                print(a, b, c)
```

Fíjate en lo que **no** hace: no razona, no despeja, no tiene ninguna idea feliz. Y acierta.

### 2 · Dos coches

Otro problema, y este no pide «una que valga», sino **la mejor**. Hay cinco cajas de 8, 7, 6, 5 y 4 kg, y dos coches. ¿Cómo las repartes para que lleven un peso parecido?

Lo natural es ser goloso: coger la más pesada y darla al coche que vaya más ligero. Sale 17 contra 13. Se llevan 4 kg.

:::{tip} Predice
¿Se puede mejor? Inténtalo antes de pulsar «Probar los 32».
:::

```{anywidget} ../widgets/reparto.mjs
{"titulo":"Cinco cajas, dos coches","etiqueta":"2 · Las cajas","idea":"Toca una caja para cambiarla de coche. Cada casilla de abajo es un reparto, con los kilos que se llevan.","cajas":[8,7,6,5,4]}
```

Sale justo: 8 + 7 en un coche y 6 + 5 + 4 en el otro. El goloso no lo ve, porque nunca pondría juntas las dos más pesadas.

¿Por qué 32? Cada caja va a un coche o al otro: 2 maneras. Con cinco cajas, 2·2·2·2·2.

### 3 · Las tres formas de «todos»

Casi siempre que pruebes todo estarás haciendo una de estas tres cosas:

```{anywidget} ../widgets/formas.mjs
{"titulo":"¿Cuántos son todos?","etiqueta":"3 · Contar casos","idea":"Elige una forma, añade cosas de una en una y mira cómo crece la lista."}
```

- **Una clave.** Cada sitio se elige por su cuenta. Como la maleta.
- **Un grupo.** Cada cosa entra o no entra. Como las cajas: las del coche A son un grupo.
- **Un orden.** Las mismas cosas, puestas en fila de otra manera. Como el orden en el que haces unos recados.

Python ya trae quien los fabrica, en `itertools`: `product` para las claves y los grupos, y `permutations` para los órdenes.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Prueba tú","etiqueta":"3 · Taller","idea":"Cambia las pistas de la maleta, o los kilos de las cajas.","archivo":"datos/03/taller.json","ejemplos":["candado","reparto"]}
```

### 4 · Para qué sirve de verdad

Primero, para **resolver**. Si los casos son pocos, has acabado. No busques nada más listo.

Segundo, y esto casi nadie lo cuenta, para **juzgar**. Tienes una idea rápida y no sabes si es buena. La comparas con probarlo todo, en casos pequeños, hasta que las dos digan algo distinto.

Un ejemplo. ¿Cuál es el mayor producto de dos números de una lista? La idea rápida: **multiplica los dos más grandes**.

:::{tip} Predice
¿Falla alguna vez? Piensa en qué lista le pondrías tú para hacerla caer.
:::

```{anywidget} ../widgets/juez.mjs
{"titulo":"El juez","etiqueta":"4 · El juez","idea":"Inventa listas al azar y compara el rápido con el que mira todas las parejas.","desde":-9,"hasta":20,"cuantos":4}
```

Dos números negativos dan un producto positivo. Si son lo bastante grandes, ganan.

Lo hemos repetido 4000 veces. La mitad de las veces, el fallo sale **en los cinco primeros intentos**. El juez encuentra enseguida lo que tú no habrías pensado.

```{anywidget} ../widgets/taller.mjs
{"titulo":"El juez, en Python","etiqueta":"4 · Taller","idea":"Arregla `rapido`: el mejor producto son los dos más grandes o los dos más pequeños. Cuando no salga nada, el juez no ha encontrado ningún fallo en mil listas.","archivo":"datos/03/taller.json","ejemplos":["juez"]}
```

Así se hizo la prueba de los 10 000 días del [capítulo 14](14-goloso.md): en cada uno, un juez lento miraba todas las combinaciones.

### 5 · El muro

Vuelve al apartado 3 y sube hasta 20 cosas. Los grupos son un millón: se miran en menos de un segundo. Los órdenes son 2 432 902 008 176 640 000. A diez millones por segundo, más de siete mil años.

Lo lógico sería pensar: pues espero a tener un ordenador mejor.

```{anywidget} ../widgets/adivina.mjs
{"titulo":"Un ordenador mil veces más rápido","etiqueta":"5 · El muro","idea":"Son grupos: cada cosa entra o no entra.","pregunta":"Hoy te da tiempo a probar todos los grupos de 30 cosas. ¿Con cuántas podrás si el ordenador es mil veces más rápido?","opciones":["Con 30 000","Con 300","Con 60","Con 39 o 40"],"acierto":3,"maximo":40,"barras":[{"nombre":"Hoy","n":30,"texto":"30 cosas"},{"nombre":"Mil veces más rápido","n":39.97,"texto":"casi 40"}],"nota":"Cada cosa más dobla los grupos. Y doblar diez veces ya es multiplicar por 1024."}
```

**El muro no se mueve comprando un ordenador mejor.** Se mueve pensando. De eso va el resto del libro: de conseguir la misma respuesta sin mirar todos los casos.

## Conexiones

- [Podar](13-podar.md) es probarlo todo, pero dejando de mirar en cuanto se ve que por ahí no hay nada.
- [No calcularlo dos veces](15-memoria.md) es darse cuenta de que muchos casos son el mismo.
- Y a veces no se conoce nada mejor que probarlo casi todo. Son los [problemas difíciles de verdad](25-dificil.md).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"ciberseguridad","ruta":"/capitulos/contrasena","texto":"El otro lado de la maleta: cuánto aguanta una contraseña si alguien las prueba todas."},{"libro":"sage","ruta":"/capitulos/combinatoria","texto":"Contar los casos sin fabricarlos."},{"libro":"haskell","ruta":"/capitulos/quickcheck","texto":"Un juez que, además, te da el fallo más pequeño."}]}
```

## La grieta

Con las cajas has visto 32 repartos. Vuelve a mirar las casillas: **están repetidas**. La primera fila, leída al revés, es la última.

Claro: cambiar los nombres de los coches no cambia el reparto. Estabas haciendo el doble de trabajo.

Probarlo todo es fácil de escribir y fácil de escribir **mal**. Hay dos fallos típicos, y los dos se esconden bien:

- **Contar de más.** Sale bien, pero tarda el doble, o cien veces más.
- **Contar de menos.** Te dejas un caso, y la respuesta puede estar ahí. Aquí ya no vale eso de que no se escapa nada.

Antes de fiarte, **calcula a mano cuántos casos tienen que salir** y compáralo con los que fabrica el programa.

## Ejercicios

1. **Cuatro cifras.** ¿Cuántas claves hay de cuatro cifras? ¿Y si sabes que todas son pares?
2. **Sin repetir.** ¿Cuántas claves de tres cifras tienen las tres distintas? Compruébalo en el primer visualizador.
3. **Más cajas.** ¿Cuántos repartos hay con 6 cajas? ¿Y con 10? ¿Cuántos hace falta mirar si no quieres verlos dos veces?
4. **En fila.** Ana, Biel, Carla y David se ponen en fila. ¿De cuántas maneras? ¿Y si Ana va siempre la primera?
5. **Corral.** Hay gallinas y conejos. Se cuentan 20 cabezas y 56 patas. ¿Qué casos probarías? ¿Cuántos son? ¿Cuál es la respuesta?
6. **Hazla caer.** Idea rápida: «en una lista, los dos números que menos se llevan son los dos más pequeños». Encuentra una lista de tres números que la tumbe.

::::{div}
:class: afondo

7. **Del revés.** Un número de dos cifras, más el mismo número escrito al revés, da 132. ¿Cuántos números lo cumplen, si ninguna cifra es 0? Resuélvelo probando, y luego sin probar.
8. **Ocho letras.** A diez millones de contraseñas por segundo, ¿cuánto se tarda en probar todas las de 8 letras minúsculas, con 26 letras? ¿Y las de 12?
::::

## Solucionario

1. 10 000, diez por cada cifra. Si son todas pares, cada cifra puede ser 0, 2, 4, 6 u 8: 5·5·5·5 = 625.
2. Son 720. La primera puede ser cualquiera de las 10. La segunda, 9. La tercera, 8. 10·9·8 = 720.
3. Con 6 cajas, 64. Con 10, 1024. Basta con mirar la mitad, 32 y 512: deja la primera caja siempre en el mismo coche.
4. De 24 maneras: 4·3·2·1. Si Ana va primera, solo se ordenan los otros tres: 6.
5. De 0 a 20 conejos: **21 casos**. Con 8 conejos y 12 gallinas salen 32 + 24 = 56 patas.
6. Por ejemplo, 1, 5 y 6. Los dos más pequeños se llevan 4, y el 5 y el 6 se llevan 1.

::::{div}
:class: afondo

7. Siete: 39, 48, 57, 66, 75, 84 y 93. Sin probar: si las cifras son A y B, la suma es 11·(A + B). Así que A + B = 12, y solo hay que contar parejas.
8. Las de 8 son 26⁸, unos 209 000 millones: menos de 6 horas. Las de 12 son 26¹², que se tarda unos 300 años. Cuatro letras más multiplican el tiempo por casi medio millón.
::::
