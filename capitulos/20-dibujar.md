---
title: "Dibujar el problema"
subtitle: ¿Qué importa, y qué sobra?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Dibuja una casa: un cuadrado con sus dos diagonales, y el tejado encima. De un solo trazo, sin levantar el lápiz y sin pasar dos veces por la misma línea.

A veces sale. A veces te quedas con una línea por pintar, y vuelves a empezar.

## La pregunta

**¿Se puede saber si va a salir antes de intentarlo?**

## La idea

Quédate con dos cosas y tira lo demás:

| En el problema | En el dibujo |
|---|---|
| Lo que hay: esquinas, sitios, personas… | Un **punto** |
| Dos que están unidos | Una **línea** |
| El tamaño, la distancia, el color | Nada. Sobra |

Se llama **grafo**. Solo dice quién está unido con quién. **Y muchas veces con eso basta.**

## Construcción

### 1 · La casa

:::{tip} Predice
Empieza en la punta del tejado. ¿Saldrá?
:::

```{anywidget} ../widgets/lapiz.mjs
{"titulo":"Sin levantar el lápiz","etiqueta":"1 · La figura","idea":"Pinta todas las líneas de un trazo. Cuando te atasques, pulsa «Contar líneas».","figuras":[{"nombre":"La casa","puntos":{"A":[18,91],"B":[82,91],"C":[82,42],"D":[18,42],"E":[50,9]},"lineas":["AB","BC","CD","DA","AC","BD","DE","EC"]},{"nombre":"El sobre","puntos":{"A":[14,86],"B":[86,86],"C":[86,14],"D":[14,14]},"lineas":["AB","BC","CD","DA","AC","BD"]},{"nombre":"Los siete puentes","puntos":{"A":[30,50],"B":[30,9],"C":[30,91],"D":[88,50]},"lineas":["AB","AB","AC","AC","AD","BD","CD"]}]}
```

Pasar por un punto gasta dos líneas: una para entrar y otra para salir. Si de un punto sale un número impar de líneas, no se pueden emparejar. **Ese punto solo puede ser el principio o el final.**

| Puntos impares | ¿Sale? |
|---|---|
| Ninguno | Sí, y acabas donde habías empezado |
| Dos | Sí, pero hay que empezar en uno, y acabas en el otro |
| Más de dos | **No, lo intentes como lo intentes** |

En la casa son dos: las esquinas de abajo. Empezando en una de ellas hay 44 maneras. Empezando en el tejado, ninguna.

### 2 · Los siete puentes

Königsberg era una ciudad partida por un río en cuatro trozos, con siete puentes. ¿Se podía dar un paseo que los cruzara todos una sola vez?

Leonhard Euler lo resolvió [en 1735](https://scholarlycommons.pacific.edu/euler-works/53/), y sin pasear. **Contó cuántos puentes llegaban a cada trozo.** Son 5, 3, 3 y 3: cuatro impares. No se puede.

Ni las calles ni las casas importaban. Ni siquiera la forma del río.

```{anywidget} ../widgets/taller.mjs
{"titulo":"¿Sale, o no sale?","etiqueta":"2 · Taller","idea":"Cada línea son dos letras, sus dos puntas. Escribe tu figura y mira qué puntos salen impares.","archivo":"datos/20/taller.json","ejemplos":["lineas"]}
```

### 3 · Un punto puede ser una situación

Un barquero tiene que pasar un lobo, una cabra y una col. En la barca cabe uno con él. Si los deja solos, el lobo se come a la cabra, y la cabra, la col. Es un problema [de hace más de mil años](https://mathshistory.st-andrews.ac.uk/HistTopics/Alcuin_book/).

```{anywidget} ../widgets/rio.mjs
{"titulo":"El lobo, la cabra y la col","etiqueta":"3 · El río","idea":"Pasa a los tres al otro lado. Cada viaje te mueve por el mapa de abajo."}
```

Cada punto del mapa es **quién está en cada orilla**. Cada línea, un viaje. Hay 16 situaciones, y solo 10 están permitidas.

El problema parecía difícil porque había que retroceder: en un viaje, la cabra vuelve. En el mapa se ve de un vistazo.

### 4 · En el programa

¿Cómo se guarda un dibujo? Con un diccionario. De cada sitio, **con quién está unido**:

```python
mapa = {}
for a, b in calles:
    mapa.setdefault(a, []).append(b)
    mapa.setdefault(b, []).append(a)
```

```{anywidget} ../widgets/taller.mjs
{"titulo":"Un barrio","etiqueta":"4 · Taller","idea":"Son doce calles. Pregunta por otro sitio, o añade una calle nueva.","archivo":"datos/20/taller.json","ejemplos":["vecinos"]}
```

La otra manera es una tabla, con una casilla para cada pareja. Con mil sitios y cinco calles en cada uno, son un millón de casillas, y casi todas vacías. En el diccionario, 5000 nombres.

::::{div}
:class: afondo

### Por qué sale siempre

Ya sabes por qué no sale con más de dos impares. ¿Y por qué tiene que salir con ninguno?

Ponte a andar sin repetir línea, hasta que no puedas seguir. **Solo te puedes quedar parado donde empezaste**: en cualquier otro punto, si has entrado, queda una línea para salir.

¿Han sobrado líneas? Alguna toca el camino que has hecho. Empieza ahí otro paseo. También volverá a su principio, y lo puedes encajar en medio del primero.

Cada vez sobran menos. Al final, todo es un solo trazo.

Con dos impares, añade una línea imaginaria entre ellos. Ahora no hay ninguno. Dibuja, y al final quítala.

::::

## Conexiones

- En [Qué me están pidiendo](01-pregunta.md) había datos que sobraban. Aquí sobra casi todo.
- El mapa del lobo tiene diez puntos y se ve. Cuando tiene un millón, lo recorre un programa: [ola a ola](21-ola.md).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"sage","ruta":"/capitulos/grafos","texto":"Los siete puentes, y los mapas convertidos en matrices."},{"libro":"git","ruta":"/capitulos/rama","texto":"La historia de un proyecto también son puntos y flechas."}]}
```

## La grieta

Dos triángulos. De todos los puntos salen dos líneas, así que no hay ninguno impar. La regla dice que sí.

```{anywidget} ../widgets/lapiz.mjs
{"titulo":"Dos triángulos","etiqueta":"La grieta","idea":"Ningún punto es impar. Inténtalo.","figuras":[{"nombre":"Dos triángulos","puntos":{"A":[10,84],"B":[24,16],"C":[42,84],"D":[58,16],"E":[90,16],"F":[76,84]},"lineas":["AB","BC","CA","DE","EF","FD"]}]}
```

La cuenta mira cada punto por separado. **No sabe si se puede llegar de uno a otro.**

Antes de contar hay que saber si todo está en una pieza. Con seis puntos se ve. Con seis mil, no: es el problema de los dos capítulos que siguen.

## Ejercicios

1. **Letras.** ¿Cuáles de estas letras se escriben de un trazo, sin repetir? S, E, H, O, A.
2. **Un puente más.** En Königsberg construyen un octavo puente, entre dos trozos cualesquiera. ¿Ya se puede dar el paseo?
3. **Apretones.** En una fiesta de 10 personas, todas se dan la mano con todas. ¿Cuántas líneas tiene el dibujo?
4. **Punto y línea.** ¿Qué serían los puntos y las líneas? a) Un horario con clases que se pisan. b) Una carrera en la que unas asignaturas van antes que otras. c) Ir de «gato» a «pera» cambiando una letra cada vez.
5. **Dos jarras.** Tienes una jarra de 3 litros y otra de 5, sin marcas. ¿Qué es aquí un punto? ¿Y una línea?
6. **Sentido único.** Las calles son de una sola dirección. ¿Qué cambiarías en el programa?

::::{div}
:class: afondo

7. **Nunca uno.** ¿Por qué no puede haber una figura con un solo punto impar?
8. **Dominó.** ¿Se pueden poner las 28 fichas del dominó en un corro, tocándose siempre números iguales? ¿Y si quitas todas las que llevan un 6?

::::

## Solucionario

1. La S y la O. La E y la A tienen cuatro puntos impares, y la H, seis.
2. Sí, lo pongan donde lo pongan. Los cuatro trozos eran impares, y el puente nuevo arregla dos. Quedan dos.
3. Salen 45. Cada una da 9, que son 90, y cada apretón se ha contado dos veces.
4. En la a, las clases, y una línea entre dos que se pisan. En la b, las asignaturas, con una flecha de la que va antes a la que va después. En la c, las palabras, unidas si solo cambia una letra.
5. Un punto es cuánta agua hay en cada jarra. Una línea, llenar una, vaciarla o echarla en la otra.
6. Quitar la segunda línea del bucle: `b` ya no apunta a `a`.

::::{div}
:class: afondo

7. Cada línea tiene dos puntas. Si sumas las líneas de todos los puntos, sale el doble de las que hay, que es par. Con un solo impar saldría impar.
8. Sí. Los puntos son los números, del 0 al 6, y cada ficha es una línea. De cada número salen 8: seis a los demás, y dos de su doble. Todo par. Sin los seises son 7, todos impares, y son seis números: no se puede.

::::
