---
title: "Por mitades"
subtitle: ¿Cómo se encuentra uno entre un millón?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Pienso un número del 1 al 100. Tú preguntas, y yo solo digo «mayor» o «menor».

Si vas por orden, 1, 2, 3…, puedes necesitar cien preguntas. Nadie juega así. Todo el mundo empieza igual: ¿es el 50?

## La pregunta

Ahora el número está entre el 1 y el millón. **¿Cuántas preguntas hacen falta?**

## La idea

Preguntar por el de en medio tira la mitad de una vez.

| En el juego | En una lista |
|---|---|
| Del 1 al 100 | Una lista **ordenada** |
| ¿Es el 50? | Mirar el de en medio |
| «Mayor» | Tirar la mitad de la izquierda |

Así que da igual cuántos haya. Lo que importa es **cuántas veces se pueden partir en dos**.

## Construcción

### 1 · Te lo adivino

:::{tip} Predice
Del 1 al 100, ¿cuántas preguntas hará como mucho? ¿Y hasta un millón?
:::

```{anywidget} ../widgets/adivino.mjs
{"titulo":"Te lo adivino","etiqueta":"1 · El juego","idea":"Piensa un número. La página pregunta siempre por el de en medio.","hasta":[100,1000,1000000]}
```

Siete preguntas con cien números. Diez con mil. **Veinte con un millón.**

Mil veces más números son solo diez preguntas más. Es porque doblar diez veces es multiplicar por 1024.

### 2 · Dos marcas

En un programa no hace falta apartar los que se tiran. Bastan dos marcas: `a` y `b`, el primer sitio y el último donde aún puede estar.

```python
def busca(x, lista):
    a = 0
    b = len(lista) - 1
    while a <= b:
        m = (a + b) // 2
        if lista[m] == x:
            return m
        if lista[m] < x:
            a = m + 1
        else:
            b = m - 1
    return None
```

:::{tip} Predice
Buscas el 30, y no está. ¿Cómo se da cuenta el programa?
:::

```{anywidget} ../widgets/marcas.mjs
{"titulo":"Quince socios","etiqueta":"2 · El programa","idea":"Son números de socio, de menor a mayor. Lo que queda por mirar está entre `a` y `b`.","archivo":"datos/05/marcas.json"}
```

Es una promesa, como las del [capítulo 4](04-siempre.md): **si está, está entre `a` y `b`**. Cada vuelta la cumple, y cada vuelta quedan menos. Cuando las marcas se cruzan no queda ningún sitio, así que no está.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Búscalo tú","etiqueta":"2 · Taller","idea":"Busca otros números. Después cambia de sitio el 41 y el 85, y vuelve a buscar el 73.","archivo":"datos/05/taller.json","ejemplos":["busca"]}
```

### 3 · Lo que te ahorras

| Socios | Uno a uno, como mucho | Por mitades, como mucho |
|---|---|---|
| 1000 | 1000 miradas | 10 miradas |
| 1 000 000 | 1 000 000 miradas | 20 miradas |
| 1 000 000 000 | 1 000 000 000 miradas | **30 miradas** |

```{anywidget} ../widgets/adivina.mjs
{"titulo":"La lista más larga","etiqueta":"3 · El logaritmo","idea":"Una lista ordenada, y se busca por mitades.","pregunta":"La lista tiene 8000 millones de nombres, como uno por persona del mundo. ¿Cuántas miradas bastan?","opciones":["Un millón","8000","240","33"],"acierto":3,"maximo":40,"barras":[{"nombre":"Mil nombres","n":10,"texto":"10 miradas"},{"nombre":"Un millón","n":20,"texto":"20 miradas"},{"nombre":"Mil millones","n":30,"texto":"30 miradas"},{"nombre":"Ocho mil millones","n":33,"texto":"33 miradas"}],"nota":"Doblar la lista cuesta **una mirada más**. Solo una."}
```

Es la familia más barata del [capítulo 2](02-pasos.md), la **logarítmica**. Ahora ya sabes de dónde sale: de partir en dos.

### 4 · Sin lista

Lo mejor de esta idea es que no necesita una lista. Le basta una pregunta que se conteste **no, no, no… y a partir de un punto, sí, sí, sí**.

Un ejemplo. Tienes diez días para corregir cuatro grupos, de 32, 27, 18 y 25 exámenes. Cada día solo te llevas a casa los de un grupo. **¿Cuántos tienes que corregir al día, como poco?**

Si con 16 al día llegas, con 17 también. Si con 8 no llegas, con 7 tampoco. En algún sitio el «no» se convierte en «sí». Hay que encontrar esa frontera.

:::{tip} Predice
Hay 32 números que probar. Encuéntrala con cinco preguntas.
:::

```{anywidget} ../widgets/frontera.mjs
{"titulo":"Exámenes al día","etiqueta":"4 · La frontera","idea":"Toca un número para saber si da tiempo. Cada respuesta vale para muchos más.","grupos":[32,27,18,25],"dias":10}
```

Nadie ha escrito una lista. Lo que se parte por la mitad es **la respuesta**.

```{anywidget} ../widgets/taller.mjs
{"titulo":"La frontera, en Python","etiqueta":"4 · Taller","idea":"Cambia los días. ¿Cuántos harían falta para corregir solo 6 al día?","archivo":"datos/05/taller.json","ejemplos":["frontera"]}
```

::::{div}
:class: afondo

### El primero de los repetidos

Si el número está varias veces, `busca` da con uno cualquiera. Para dar con el primero se busca una frontera: **¿este ya es mayor o igual que `x`?** No, no, no… sí, sí, sí.

```python
def primero(x, lista):
    a = 0
    b = len(lista)
    while a < b:
        m = (a + b) // 2
        if lista[m] >= x:
            b = m
        else:
            a = m + 1
    return a
```

Ahora `b` puede ser el sitio bueno, y por eso no se le resta 1. Python lo trae hecho: es `bisect_left`, en el módulo `bisect`.
::::

## Conexiones

- En [Mezclar](07-mezcla.md) también se parte en dos, pero ahí hay que trabajar en las dos mitades. Aquí una se tira, y por eso sale tan barato.
- En el capítulo 18 se encuentra un dato sin buscarlo: se va directo.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"git","ruta":"/capitulos/revisar","texto":"`git bisect`: qué cambio estropeó el programa, entre dieciséis, preguntando por mitades."},{"libro":"cpp","ruta":"/capitulos/algoritmos","texto":"`lower_bound`: la frontera, ya hecha."},{"libro":"julia","ruta":"/capitulos/ecuaciones-optimizacion","texto":"La misma idea para resolver una ecuación."}]}
```

## La grieta

Coge los quince socios y barájalos. Están todos. Búscalos uno a uno con `busca`.

De media encuentra **4**. De los otros 11 dice que no son socios. Y no avisa de nada.

Partir por la mitad solo vale si la lista está **ordenada**. El programa no lo comprueba, porque para comprobarlo tendría que mirarla entera, y entonces ya no ahorraría nada.

Queda otra cuenta: ordenar también cuesta. Si vas a buscar una sola vez, mira uno a uno y acabas antes. **Ordenar compensa cuando vas a buscar muchas veces.** Cómo se ordena es lo que viene ahora.

## Ejercicios

1. **Síguelo.** En la lista de los quince socios, ¿qué números mira al buscar el 24?
2. **Los afortunados.** ¿Cuál de los quince se encuentra con una sola mirada? ¿Cuántos, con dos? ¿Y con cuatro?
3. **Una más.** ¿Cuántas miradas hacen falta, como mucho, con 2000 datos? ¿Y con 2048?
4. **¿Compensa?** Tienes un millón de nombres sin ordenar. Buscar uno a uno cuesta un millón de miradas. Ordenarlos cuesta veinte millones, y después cada búsqueda son veinte. ¿A partir de cuántas búsquedas sale a cuenta ordenar?
5. **La raíz.** Busca, partiendo por la mitad, el mayor número entero que multiplicado por sí mismo no pasa de 2 000 000. ¿Qué pregunta haces cada vez?
6. **¿Sirve?** Di si se puede buscar por mitades: a) el primer día del año con más de 30 grados; b) el primer día en que la lluvia de todo el año, sumada, pasó de 100 litros.

::::{div}
:class: afondo

7. **Cuántos hay.** Una lista ordenada de números enteros tiene muchos repetidos. ¿Cómo sabes cuántas veces está el 7, sin contarlos uno a uno?
8. **Dos bombillas.** Un edificio tiene 100 pisos. Quieres saber el primero desde el que se rompe una bombilla al caer, si es que hay alguno. Con muchas bombillas bastan 7 pruebas. ¿Y si solo tienes dos?
::::

## Solucionario

1. El 41, el 17, el 29 y el 24.
2. El 41, el de en medio. Con dos, 2: el 17 y el 64. Con tres, 4. Con cuatro, 8. Y 1 + 2 + 4 + 8 = 15.
3. Con 2000, 11. Con 2048, 12: es el primer tamaño que necesita una más.
4. A partir de 21. Con 20 búsquedas, uno a uno son 20 millones, y ordenando, 20 millones y 400.
5. «¿n·n pasa de 2 000 000?». Es 1414, porque 1414·1414 = 1 999 396 y 1415·1415 ya se pasa. Entre 1 y 2000 son 11 preguntas.
6. a) No. Puede hacer calor un día, refrescar y volver: las respuestas no van «no, no, sí, sí». b) Sí. Una suma de lluvia nunca baja: una vez que pasa de 100, se queda por encima.

::::{div}
:class: afondo

7. Con dos fronteras: `primero(8, lista) - primero(7, lista)`. Donde empiezan los 8 menos donde empiezan los 7.
8. Con 14. Partir por la mitad no vale: si la primera se rompe en el 50, con la otra hay que ir piso a piso, hasta 49 veces más. Se tira la primera desde el 14, luego 13 más arriba, el 27, luego 12 más, el 39… Cada tiro gasta una prueba, y por eso el salto siguiente es uno más corto. 14 + 13 + … + 1 = 105, que ya cubre los 100.
::::
