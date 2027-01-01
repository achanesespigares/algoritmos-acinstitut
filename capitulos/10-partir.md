---
title: "Partir y juntar"
subtitle: ¿Y si lo resuelvo en pequeño?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Tres postes y una torre de discos. Hay que llevarla del primero al último, de disco en disco, y sin poner nunca uno grande encima de uno pequeño.

Con tres discos sale jugando. Con ocho te pierdes a los dos minutos.

## La pregunta

Imagina que ya sabes mover siete. **¿Sabrías mover ocho?**

## La idea

| Paso | En la torre |
|---|---|
| **1 · Un caso tan pequeño que sale solo** | Sin discos no hay nada que hacer |
| **2 · El mismo problema, más pequeño** | Mover los siete de arriba |
| **3 · Juntar** | Mover el grande, y poner los siete encima |

Lo difícil es el paso 2, y no por las cuentas. Hay que atreverse a no pensarlo: **da por hecho que el pequeño sale, y ocúpate solo de juntar.**

## Construcción

### 1 · La torre

:::{tip} Predice
¿Cuántos movimientos hacen falta con tres discos? ¿Y con cuatro?
:::

```{anywidget} ../widgets/torre.mjs
{"titulo":"La torre de Hanói","etiqueta":"1 · La torre","idea":"Muévela tú. Después, pide al programa que lo haga y fíjate en las tres partes.","archivo":"datos/10/torre.json"}
```

Con tres son 7. Con cuatro, 15: los 7 de antes, el grande, y otra vez 7. Con cada disco más, **el doble y uno más**.

El programa dice eso mismo:

```python
def mueve(n, desde, hasta, otra):
    if n == 0:
        return
    mueve(n - 1, desde, otra, hasta)
    print(desde, '→', hasta)
    mueve(n - 1, otra, hasta, desde)
```

La función se llama a sí misma. Eso es la **recursión**: resolver un problema con el mismo problema, más pequeño. Las dos primeras líneas son la salida. Sin ellas no pararía nunca.

Este juego lo inventó un matemático, Édouard Lucas, [en 1883](https://mathshistory.st-andrews.ac.uk/Extras/Hanoi/). Lo vendía con una leyenda: unos sacerdotes mueven una torre de 64 discos de oro, y cuando acaben se acabará el mundo. Son 18 446 744 073 709 551 615 movimientos. A uno por segundo, más de quinientos mil millones de años.

### 2 · Una sola mitad

La torre parte mal: quita un disco y se queda con dos problemas casi igual de grandes. Veamos uno que parte bien.

Quieres 3 elevado a 13. Puedes multiplicar trece veces. O puedes darte cuenta de esto: **si ya tuvieras 3⁶, bastaría con multiplicarlo por sí mismo, y por 3 una vez más.**

```python
def potencia(x, n):
    if n == 0:
        return 1
    mitad = potencia(x, n // 2)
    if n % 2 == 0:
        return mitad * mitad
    return mitad * mitad * x
```

Son los tres pasos otra vez. El caso que sale solo, el mismo problema con la mitad, y juntar.

```{anywidget} ../widgets/adivina.mjs
{"titulo":"Mil veces","etiqueta":"2 · La potencia","idea":"Un número elevado a 1000.","pregunta":"Multiplicando de una en una son 1000 multiplicaciones. ¿Cuántas hace el programa?","opciones":["500","100","16","3"],"acierto":2,"maximo":1000,"barras":[{"nombre":"De una en una","n":1000,"texto":"1000"},{"nombre":"Partiendo","n":16,"texto":"16"}],"nota":"El exponente se parte por la mitad: 1000, 500, 250, 125, 62, 31, 15, 7, 3, 1. Son diez números. Cada uno cuesta una multiplicación, o dos si es impar."}
```

```{anywidget} ../widgets/taller.mjs
{"titulo":"Partir, en Python","etiqueta":"2 · Taller","idea":"Prueba la torre con 4 discos. En la potencia, sube el exponente a 1000 y mira cuánto suben los pasos.","archivo":"datos/10/taller.json","ejemplos":["torre","potencia"]}
```

### 3 · En cuántos trozos

Entonces, ¿partir es rápido o es lento? Depende de dos cosas: **cuántos trozos** salen y **de qué tamaño**.

:::{tip} Predice
Dos trozos de la mitad, o dos trozos de uno menos. ¿Se notará la diferencia?
:::

```{anywidget} ../widgets/trozos.mjs
{"titulo":"Cuántos trozos hay","etiqueta":"3 · Las filas","idea":"Cada fila son los trozos que salen al partir los de la fila de encima.","tallas":[4,8,16],"formas":[{"trozos":1,"nombre":"1 de la mitad","quien":"Buscar por mitades, o la potencia"},{"trozos":2,"nombre":"2 de la mitad","quien":"Ordenar mezclando"},{"trozos":3,"nombre":"3 de la mitad","quien":"Multiplicar con tres productos"},{"trozos":4,"nombre":"4 de la mitad","quien":"Multiplicar con cuatro productos"},{"trozos":2,"menos":true,"nombre":"2 de uno menos","quien":"La torre"}]}
```

Con 16 datos, dos de la mitad son 31 trozos. Dos de uno menos, 65 535.

Si los trozos son de la mitad, hay pocas filas. Si son de uno menos, hay tantas filas como datos, y cada una dobla la anterior. **Partir por la mitad es lo que lo hace rápido.**

::::{div}
:class: afondo

### Tres productos en vez de cuatro

Para multiplicar 47 por 86 en el colegio se hacen cuatro productos: 4·8, 4·6, 7·8 y 7·6. Con números de mil cifras son un millón de productos. Durante siglos nadie supo hacerlo con menos.

En 1960, Andréi Kolmogórov propuso en su seminario de Moscú que no se podía. Un estudiante de 23 años, Anatoli Karatsuba, [volvió en menos de una semana](https://institucional.us.es/blogimus/?p=12491) con una manera de hacerlo.

```{anywidget} ../widgets/cruz.mjs
{"titulo":"El truco de Karatsuba","etiqueta":"3 · Con tres","idea":"Cuatro casillas. Mira cómo se averiguan las cuatro con tres productos.","parejas":[[47,86],[23,41],[98,76]]}
```

Un producto menos, de cuatro, parece poco. Pero se ahorra **en cada fila**: con números de 1024 cifras son 59 049 productos en vez de 1 048 576.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Multiplicar como Karatsuba","etiqueta":"3 · Taller","idea":"Prueba con números más largos. El resultado es el de siempre.","archivo":"datos/10/taller.json","ejemplos":["producto"]}
```
::::

## Conexiones

- [Buscar por mitades](05-mitades.md) parte en dos y tira un trozo. [Ordenar mezclando](07-mezcla.md) parte en dos y trabaja con los dos.
- Volver atrás también es una función que se llama a sí misma, pero con caminos en vez de trozos. Es el [capítulo 12](12-atras.md).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"haskell","ruta":"/capitulos/recursion","texto":"Aquí la recursión no es una opción: no hay bucles."},{"libro":"c","ruta":"/capitulos/pila","texto":"Dónde espera cada llamada hasta que acaban las que ha hecho."},{"libro":"sage","ruta":"/capitulos/rsa","texto":"`power_mod`: la misma potencia, con los números con los que se cifra un mensaje."}]}
```

## La grieta

La potencia se puede escribir más corta. Parece la misma idea:

```python
def potencia(x, n):
    if n == 0:
        return 1
    if n % 2 == 0:
        return potencia(x, n // 2) * potencia(x, n // 2)
    return potencia(x, n // 2) * potencia(x, n // 2) * x
```

Da el mismo resultado. Pero para llegar a 1000, la de antes se llama 11 veces. Esta, **2047**.

Las dos mitades son la misma, y la estás calculando dos veces. Has cambiado «1 de la mitad» por «2 de la mitad», y todo lo ganado se ha perdido.

**Partir solo ayuda si los trozos son distintos.** Cuando se repiten, hace falta otra idea: [no calcularlo dos veces](15-memoria.md).

## Ejercicios

1. **Uno más.** Con cinco discos son 31 movimientos. ¿Y con seis? ¿Y con diez?
2. **El pequeño.** En la torre de cuatro, ¿cuántas veces se mueve el disco más pequeño?
3. **A mano.** ¿Cuántas multiplicaciones hace el programa para calcular 3 elevado a 20?
4. **Sin salida.** Quita las dos primeras líneas de dentro de `potencia` y ejecútalo. ¿Qué pasa? ¿Por qué?
5. **El torneo.** 64 jugadores, y quien pierde se va. ¿Cuántas rondas hay? ¿Cuántos partidos?
6. **El mayor.** Para encontrar el mayor de 8 números, partes la lista en dos, buscas el mayor de cada mitad y comparas los dos. ¿Cuántas comparaciones haces? ¿Ganas algo?

::::{div}
:class: afondo

7. **Con tres.** Multiplica 23 por 41 con tres productos.
8. **Solo al de al lado.** Otra torre: cada disco solo puede pasar al poste vecino, así que de A a C hay que parar en B. ¿Cuántos movimientos con tres discos?
::::

## Solucionario

1. Con seis, 63: el doble y uno más. Con diez, 1023.
2. 8 de las 15. Uno sí y otro no.
3. Hace 7. El exponente baja así: 20, 10, 5, 2, 1. Son cinco números, y dos son impares: 5 + 2.
4. `RecursionError`. Al llegar a 0, la mitad de 0 es 0, y se llama a sí misma para siempre. El caso que sale solo es lo que la para.
5. Seis rondas, porque 64 se parte en dos seis veces. Y 63 partidos: cada uno echa a un jugador, y hay que echar a 63.
6. Haces 7: cuatro, dos y una. Mirando la lista de una pasada también son 7. Aquí partir no gana nada, porque juntar cuesta poco, pero hay que mirar todos los trozos.

::::{div}
:class: afondo

7. 2·4 = 8, 3·1 = 3 y (2 + 3)·(4 + 1) = 25. Lo que falta es 25 − 8 − 3 = 14. Y 800 + 140 + 3 = 943.
8. Son 26. Para mover n hacen falta tres veces los n − 1: a C, de vuelta a A, y a C. En medio, el grande da dos pasos. Salen 2, 8 y 26: siempre una potencia de 3, menos 1.
::::
