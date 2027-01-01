---
title: "Por qué funciona siempre"
subtitle: ¿Cómo lo sé, si no puedo probarlo todo?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

Este capítulo entero es «A fondo». Si vas por la ruta base, quédate con una frase: **probar muchas veces dice que aún no ha fallado; una demostración dice por qué no puede fallar**.

## Punto de partida

Alguien te dice: «Coge un número, del 1 en adelante. Multiplícalo por sí mismo, luego por 991, y suma 1. **Nunca te saldrá un cuadrado**», como el 9, el 16 o el 25.

Pruebas con el 1, con el 2, con el 3. Nada. Haces un programa y prueba un millón. Nada.

## La pregunta

**¿Cuántas veces hay que probar para estar seguro?**

## La idea

| Probar | Demostrar |
|---|---|
| Mira casos, de uno en uno | Mira **lo que tienen todos en común** |
| Dice que aún no ha fallado | Dice **por qué no puede fallar** |
| Con un solo fallo se acaba la discusión | Sin fallos posibles, también |

Un caso que falla se llama **contraejemplo**, y basta con uno. Pero que no lo encuentres no quiere decir que no exista.

## Construcción

### 1 · Un millón de aciertos

:::{tip} Predice
Prueba hasta tres millones. ¿Apostarías a que no falla nunca?
:::

```{anywidget} ../widgets/cuadrados.mjs
{"titulo":"¿Nunca sale un cuadrado?","etiqueta":"1 · Probar","idea":"Las pruebas las hace tu navegador, ahora. Cuando te canses, ve al primero que falla.","falla":"12055735790331359447442538767"}
```

Falla. El primero tiene **29 cifras**. Ningún ordenador habría llegado probando: se encuentra con matemáticas.

No hay un número de pruebas que sea «bastante».

### 2 · El tablero sin dos esquinas

Ahora al revés: algo que **no se puede hacer**, y cómo estar seguro.

A un tablero le quitan dos esquinas opuestas. Una ficha de dominó tapa dos casillas vecinas. ¿Puedes taparlo entero, sin que sobre ni se salga nada?

:::{tip} Predice
Empieza con el de 4 × 4: quedan 14 casillas, justo para 7 fichas. Inténtalo un rato antes de pulsar «Pintar».
:::

```{anywidget} ../widgets/tablero.mjs
{"titulo":"Fichas de dominó","etiqueta":"2 · El tablero","idea":"Toca dos casillas vecinas para poner una ficha. Toca una ficha para quitarla.","lados":[4,6,8]}
```

Un programa puede probar todas las maneras de ir poniendo fichas:

| Tablero | Lo que intenta | Maneras que encuentra |
|---|---|---|
| 4 × 4 | 34 | 0 |
| 6 × 6 | 5350 | 0 |
| 8 × 8 | 9 532 255 | 0 |

Con el de 8 × 8 ya son nueve millones y medio. Con uno de 100 × 100 no acabaría nunca.

Ahora pulsa «Pintar». **Cada ficha tapa una casilla clara y una oscura, siempre.** Pero las dos esquinas que faltan eran del mismo color. En el de 8 × 8 quedan 32 de un color y 30 del otro: no se puede.

Y vale también para el de 100 × 100, sin mover una sola ficha. Eso es una demostración: **un motivo que sirve para todos los casos a la vez**.

### 3 · Lo que promete un bucle

Vamos a un programa. Este busca el número más grande de una lista:

```python
mayor = lista[0]
for x in lista:
    if x > mayor:
        mayor = x
```

¿Por qué funciona con *cualquier* lista? Porque en cada vuelta cumple una **promesa**:

> `mayor` es el más grande de los que ya se han mirado.

```{anywidget} ../widgets/promesa.mjs
{"titulo":"La promesa se cumple","etiqueta":"3 · El bucle","idea":"Con «Predicción», di si `mayor` va a cambiar. Mira la promesa en cada vuelta.","archivo":"datos/04/promesa.json","cual":"buena"}
```

Hay que comprobar tres momentos, y ninguno depende de la lista:

1. **Al empezar.** `mayor` es el primero de la lista. En cuanto se mira, es el más grande de uno.
2. **En cada vuelta.** Si la promesa se cumplía antes, se sigue cumpliendo. Si el nuevo es mayor, pasa a ser él. Si no, sigue el de antes.
3. **Al acabar.** Ya se han mirado todos. Así que `mayor` es el más grande **de toda la lista**.

A una promesa así se la llama **invariante**: lo que no cambia mientras todo lo demás cambia.

### 4 · Una promesa rota

Mucha gente lo escribe empezando por 0:

:::{tip} Predice
Con `mayor = 0` y la lista 3, 7, 2, 9, 4, sale bien. ¿Con qué lista saldría mal?
:::

```{anywidget} ../widgets/promesa.mjs
{"titulo":"La promesa se rompe","etiqueta":"4 · El fallo","idea":"El mismo bucle, empezando por 0, con una lista de números negativos.","archivo":"datos/04/promesa.json","cual":"mala"}
```

La promesa ya falla en la primera vuelta: el 0 no está en la lista. Lo demás del programa está bien.

Por eso sirven las promesas aunque no seas matemático: **te dicen en qué línea mirar**. Y se pueden escribir dentro del programa, con `assert`:

```{anywidget} ../widgets/taller.mjs
{"titulo":"La promesa, dentro del programa","etiqueta":"4 · Taller","idea":"`assert` para el programa si algo no es verdad. Cambia `mayor = lista[0]` por `mayor = 0` y mira en qué línea se queja.","archivo":"datos/04/taller.json","ejemplos":["promesa"]}
```

### 5 · ¿Y acaba?

Falta una cosa. Un programa puede cumplir todas sus promesas y **no acabar nunca**.

Para saber que acaba hay que encontrar algo que baje en cada vuelta y que no pueda bajar para siempre. En el bucle de antes es fácil: cada vez queda un número menos por mirar.

No siempre es fácil. Prueba con esta regla: si el número es par, divídelo entre 2. Si es impar, multiplícalo por 3 y súmale 1. Para cuando llegues al 1.

```python
while n != 1:
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
```

```{anywidget} ../widgets/collatz.mjs
{"titulo":"¿Llega siempre al 1?","etiqueta":"5 · Acabar","idea":"Elige por qué número empezar. El dibujo es la altura en cada paso.","ejemplos":[6,7,27,97]}
```

Ninguno de los que pruebes se quedará dando vueltas. En 2025 se publicó que se habían comprobado [todos hasta 2⁷¹](https://link.springer.com/article/10.1007/s11227-025-07337-0), un número de 22 cifras.

Y nadie ha conseguido demostrarlo. Es la **conjetura de Collatz**. Son cinco líneas, y **no se sabe si acaban siempre**.

## Conexiones

- En [Elegir lo mejor cada vez](14-goloso.md) hay otra manera de demostrar: cambiar poco a poco la solución de otro por la tuya sin que empeore.
- Buscar por mitades, en el capítulo 5, tiene una promesa preciosa: «si está, está entre estas dos marcas».
- El juez del [capítulo 3](03-todo.md) y las demostraciones se llevan bien. El juez encuentra los fallos deprisa. La demostración dice cuándo puedes dejar de buscar.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"lean","ruta":"/capitulos/induccion","texto":"Una demostración que revisa el ordenador, línea a línea."},{"libro":"haskell","ruta":"/capitulos/demostrar","texto":"Las fichas que se tiran unas a otras: la misma idea, sin bucles."},{"libro":"python","ruta":"/capitulos/algoritmo","texto":"Por qué acaba el algoritmo de Euclides, que tiene más de dos mil años."},{"libro":"c","ruta":"/capitulos/indefinido","texto":"Qué pasa cuando un número no cabe donde lo guardas."}]}
```

## La grieta

Jon Bentley explicó la búsqueda por mitades en un libro famoso, *Programming Pearls*, y demostró que su programa era correcto.

En 2006, un ingeniero de Google, Joshua Bloch, [contó](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/) que tenía un fallo. Estaba en la línea que calcula el medio: `(a + b) / 2`. Con listas de unos mil millones de elementos, o más, `a + b` no cabe en un entero de 32 bits, y el medio sale negativo.

La demostración no estaba mal. **Daba por hecho que sumar dos números siempre sale bien**, y en aquel ordenador no era verdad.

Una demostración vale lo que valga lo que da por supuesto. En Python, por cierto, ese fallo no existe: los enteros crecen lo que haga falta.

## Ejercicios

1. **Túmbala.** «La suma de dos números primos es siempre par.» Busca un contraejemplo.
2. **Siempre par.** n·n − n es par con cualquier número entero. No pruebes: explica por qué. Pista: n·n − n = n·(n − 1).
3. **Otras dos esquinas.** A un tablero de 4 × 4 le quitan dos esquinas **del mismo lado**. ¿Sirve el argumento de los colores para decir que no se puede? ¿Se puede?
4. **La promesa de sumar.** Un bucle hace `total = total + x` con cada número, empezando por 0. ¿Qué promete `total`? Comprueba los tres momentos.
5. **¿Acaba?** `while n != 1: n = n - 2`. ¿Qué pasa si empieza en 9? ¿Y si empieza en 10?
6. **A mano.** Haz el recorrido de Collatz del 7. ¿Cuántos pasos son?

::::{div}
:class: afondo

7. **Cinco por cinco.** Un tablero de 5 × 5 tiene 25 casillas. Si quitas una quedan 24, justo para 12 fichas. ¿Se puede tapar quitando una esquina? ¿Y quitando la casilla de al lado de una esquina?
8. **Cuarenta primos.** n·n + n + 41 da un número primo con n = 0, 1, 2… hasta 39. Encuentra, sin probar ninguno, un n con el que seguro que no lo da.
::::

## Solucionario

1. 2 + 3 = 5, que es impar. El 2 es el único primo par, y con él basta.
2. Son dos números seguidos multiplicados, y de dos seguidos siempre hay uno par. Así que el producto es par.
3. No sirve: esas dos esquinas son de colores distintos, y quedan 7 claras y 7 oscuras. Que el argumento no lo prohíba no quiere decir que se pueda. Hay que enseñar una manera, y la hay: una ficha en la fila de arriba, entre las dos esquinas, y dos fichas tumbadas en cada una de las otras tres filas.
4. Promete que `total` es la suma de los que ya se han mirado. Al empezar es 0, y no se ha mirado ninguno. En cada vuelta se añade justo el nuevo. Al acabar se han mirado todos.
5. Desde 9 baja de dos en dos, 7, 5, 3, 1, y acaba. Desde 10 pasa por el 2, el 0 y el −2, y sigue bajando para siempre: se salta el 1.
6. 7, 22, 11, 34, 17, 52, 26, 13, 40, 20, 10, 5, 16, 8, 4, 2, 1. Son 16 pasos.

::::{div}
:class: afondo

7. Con 25 casillas hay 13 de un color y 12 del otro, y las esquinas son del color de 13. Si quitas una esquina quedan 12 y 12, y se puede: hay 192 maneras. Si quitas la de al lado quedan 13 y 11, y no se puede.
8. Con n = 41 los tres sumandos son múltiplos de 41: 41·41 + 41 + 41 = 41·43. Lo mismo pasa con cualquier múltiplo de 41. El primero que falla es el anterior, n = 40: 40·40 + 40 + 41 = 41·41.
::::
