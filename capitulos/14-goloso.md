---
title: "Elegir lo mejor cada vez"
subtitle: ¿Basta con ser goloso?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Estás en la caja de una tienda y tienes que devolver 8 céntimos. Coges una moneda de 5, luego una de 2 y luego una de 1.

Nadie te lo ha enseñado. Pones la más grande que cabe, miras cuánto falta y repites. No piensas en lo que vendrá después, y no deshaces nada.

## La pregunta

Cada vez eliges lo mejor que tienes delante. **¿Al final te queda lo mejor?**

## La idea

| En la caja | En un algoritmo |
|---|---|
| Pones la moneda más grande que cabe | Eliges **lo mejor ahora** |
| No la devuelves al cajón | **No vuelves atrás** |
| Miras cuánto falta, y otra vez | Repites con **un problema más pequeño** |

A un algoritmo así se le llama **voraz**, o **goloso** (*greedy*, en inglés). Es rápido porque no duda.

**Pero no avisa cuando se equivoca.** Este capítulo va de eso: de saber cuándo te puedes fiar.

## Construcción

### 1 · Con las manos

:::{tip} Predice
Tienes monedas de 1, 2, 5 y 10. ¿Con cuántas das 18?
:::

```{anywidget} ../widgets/cambio.mjs
{"titulo":"Da tú el cambio","etiqueta":"1 · Con las manos","idea":"Toca las monedas para ponerlas. Cada una ocupa en la tira lo que vale.","monedas":[10,5,2,1],"cantidades":[8,18,26,39]}
```

Prueba las cuatro cantidades. Poner siempre la más grande no falla ninguna vez. **Con estas monedas.**

### 2 · El programa

Lo que has hecho con las manos cabe en siete líneas:

```python
def cambio(falta, monedas):
    dado = []
    for moneda in monedas:
        while moneda <= falta:
            dado.append(moneda)
            falta = falta - moneda
    return dado
```

El `for` recorre las monedas, de la más grande a la más pequeña. El `while` dice: mientras quepa, pon otra igual.

Busca en el programa dónde se arrepiente. No hay ninguna línea que quite una moneda.

```{anywidget} ../widgets/paso.mjs
{"titulo":"El goloso, línea a línea","etiqueta":"2 · El programa","idea":"`cambio(8, [10, 5, 2, 1])`. Cada paso es una línea que se ejecuta. Con «Predicción», di tú si la moneda cabe.","archivo":"datos/14/pasos.json","cual":"8"}
```

Son 20 pasos. Así se mide un algoritmo en este libro: contando las líneas que se ejecutan, y no los segundos. Los segundos dependen del ordenador.

### 3 · Cambia las monedas

Imagina un país con monedas de 1, 3 y 4.

:::{tip} Predice
Tienes que dar 6. ¿Qué hará el goloso? ¿Y tú?
:::

```{anywidget} ../widgets/cambio.mjs
{"titulo":"El país del 1, el 3 y el 4","etiqueta":"3 · Otras monedas","idea":"Busca la manera de usar menos monedas que el goloso.","monedas":[4,3,1],"cantidades":[6,10,14]}
```

El goloso pone la de 4. Le faltan 2, y 2 solo se hacen con dos de 1. Total: tres monedas.

Con dos de 3 bastaba. Pero para eso había que **renunciar a la más grande**, y el goloso no renuncia.

El programa no ha cambiado ni una letra. Han cambiado las monedas.

### 4 · No es un invento

Hubo un país así. En el Reino Unido, hasta 1969, convivían el [florín](https://en.wikipedia.org/wiki/Florin_(British_coin)), de 24 peniques, y la [media corona](https://en.wikipedia.org/wiki/Half_crown_(British_coin)), de 30.

Para dar 48 peniques, la regla de la caja pone 30 + 12 + 6. Son tres monedas. **Dos florines hacían lo mismo.**

Con los euros no pasa. ¿Cómo lo sabes? No puedes probar todas las cantidades, porque no se acaban nunca.

### 5 · Hasta dónde hay que probar

Por suerte, hay un tope. En 1994, Dexter Kozen y Shmuel Zaks [demostraron](https://www.cs.cornell.edu/~kozen/Papers/change) esto, para monedas entre las que esté la de 1:

> Si ser goloso falla alguna vez, la primera es **antes de la suma de las dos monedas más grandes**.

Con 1, 2, 5 y 10, basta con probar hasta 14. Con las monedas de euro, hasta 2,99 €.

:::{tip} Predice
Con 1, 2, 5 y 10 no falla. Añades una moneda de 12, y ahora tienes más donde elegir. ¿Irá mejor o peor?
:::

```{anywidget} ../widgets/fiar.mjs
{"titulo":"¿De qué monedas te puedes fiar?","etiqueta":"5 · La prueba","idea":"Cada casilla es una cantidad. Pon y quita monedas, y toca una casilla para ver los dos cambios.","hasta":12,"sistemas":[{"nombre":"1, 2, 5 y 10","monedas":[1,2,5,10]},{"nombre":"1, 3 y 4","monedas":[1,3,4]},{"nombre":"Euros","monedas":[1,2,5,10,20,50,100,200]},{"nombre":"Reino Unido, en peniques","monedas":[1,3,6,12,24,30]}]}
```

Con la de 12, el 15 se estropea: el goloso pone 12 + 2 + 1, y antes ponía 10 + 5. **Más donde elegir, y peor resultado.**

Inventa un país tú: la moneda de 1 y dos más, hasta la de 12. Hay 55 maneras. En 28, ser goloso falla.

### 6 · Entonces, ¿para qué sirve?

Para ir deprisa. La otra manera de acertar es probarlo todo:

```python
def mejor(falta):
    if falta == 0:
        return 0
    prueba = []
    for moneda in monedas:
        if moneda <= falta:
            prueba.append(1 + mejor(falta - moneda))
    return min(prueba)
```

Para dar 6, prueba a empezar por cada moneda. En cada caso, vuelve a probar con lo que falta. Al final se queda con lo que menos monedas gasta. No falla nunca.

:::{tip} Predice
Con monedas de 1, 2, 5 y 10, el goloso da 40 en 23 pasos. ¿Cuántos necesita probarlo todo?
:::

| Hay que dar | El goloso | Probarlo todo |
|---|---|---|
| 10 | 14 pasos | 2739 pasos |
| 20 | 17 pasos | 586 482 pasos |
| 30 | 20 pasos | 125 266 171 pasos |
| 40 | 23 pasos | **26 755 280 398 pasos** |

Si tu ordenador diera diez millones de pasos por segundo, la última tardaría tres cuartos de hora. Y acabaría diciendo lo mismo que el goloso: cuatro monedas.

Aquí tienes los dos, y un tercero que los compara en los casos pequeños:

```{anywidget} ../widgets/taller.mjs
{"titulo":"Tócalo tú","etiqueta":"6 · Taller","idea":"Cambia las monedas o la cantidad y pulsa Ejecutar. Debajo salen los pasos.","archivo":"datos/14/taller.json","ejemplos":["cambio","mejor","fiar"]}
```

### 7 · Otro problema: un aula

Una academia tiene un aula, y varias clases la piden el mismo día. Algunas se pisan. ¿Cuántas caben, como mucho?

Ser goloso aquí también es elegir una, tachar las que chocan con ella y repetir. Pero ¿qué es «lo mejor»? Hay varias reglas que suenan bien.

:::{tip} Predice
Elige tu regla antes de probarla. ¿Cuál te parece la más sensata?
:::

```{anywidget} ../widgets/aula.mjs
{"titulo":"Un aula y cuatro reglas","etiqueta":"7 · El aula","idea":"Prueba las cuatro reglas en los tres días. La tabla de abajo se va rellenando.","archivo":"datos/14/aula.json","dias":"dias"}
```

Dos se caen enseguida:

- **La que antes empieza** falla el lunes. La primera dura cinco horas y deja fuera a tres.
- **La más corta** falla el martes. Coge dos clases de una hora, y esas dos dejan fuera a tres.

Las otras dos aciertan los tres días: la que choca con menos y la que antes acaba.

### 8 · Diez mil días

Tres días son pocos. Inventamos 10 000 al azar, con diez clases cada uno. En cada uno, un programa prueba todas las combinaciones y apunta cuántas caben como mucho.

```{anywidget} ../widgets/adivina.mjs
{"titulo":"Diez mil días inventados","etiqueta":"8 · La prueba","idea":"Cada barra dice en cuántos días acierta la regla.","pregunta":"¿Qué regla no falla ni un solo día?","opciones":["La que antes empieza","La más corta","La que choca con menos","La que antes acaba"],"acierto":3,"maximo":10000,"barras":[{"nombre":"La que antes empieza","n":6803,"texto":"6803"},{"nombre":"La más corta","n":9593,"texto":"9593"},{"nombre":"La que choca con menos","n":9999,"texto":"9999"},{"nombre":"La que antes acaba","n":10000,"texto":"10 000"}],"nota":"Mira la tercera: acierta 9999 días y **falla uno**. En las barras no se nota."}
```

La que choca con menos falla **un día de diez mil**: el 5695. Si hubieras parado en cinco mil, habrías jurado que era buena.

Aquí está ese día:

```{anywidget} ../widgets/aula.mjs
{"titulo":"El día 5695","etiqueta":"8 · El que falla","idea":"Prueba «La que choca con menos» y mira qué coge primero.","archivo":"datos/14/aula.json","dias":"raro"}
```

La F solo choca con dos. Pero son la E y la G, las dos que hacían falta.

**Probar muchas veces no demuestra que algo sea verdad. Solo dice que aún no ha fallado.**

¿Y la que antes acaba? Lleva diez mil aciertos. Con eso no basta, ya lo has visto. Lo que la salva es que **se puede demostrar**.

::::{div}
:class: afondo

### Por qué no falla nunca

Alguien te enseña el mejor horario posible, sin decirte cómo lo ha hecho. Tú tienes el tuyo, hecho con la regla. Mira la primera clase de cada uno.

1. La tuya es la que antes acaba de todas. Así que acaba a la vez que la suya, o antes.
2. En su horario, cambia su primera clase por la tuya. No pisa a la segunda, porque no acaba más tarde. Y sigue habiendo las mismas clases.
3. Ahora los dos horarios empiezan igual. Tacha esa clase y las que chocan con ella. Queda un día más pequeño. Repite.

Al final, su horario se ha convertido en el tuyo sin perder ni una clase. **El tuyo ya era de los mejores.**

Se llama **argumento de intercambio**. Inténtalo con la regla de la más corta y verás dónde se rompe: en el paso 2, tu clase puede pisar a la segunda.
::::

### 9 · Ordenar y pasar una vez

Este es el programa del aula:

```python
def acaba(clase):
    return clase[2]

libre = 0
elegidas = []
for clase in sorted(clases, key=acaba):
    nombre, empieza, termina = clase
    if empieza >= libre:
        elegidas.append(nombre)
        libre = termina
```

Primero ordena las clases por la hora a la que acaban. Después pasa por la lista **una sola vez**: si el aula ya está libre, la clase entra.

Casi todos los golosos son así. La idea está en **por qué ordenas**. Lo demás es recorrer una lista.

```{anywidget} ../widgets/taller.mjs
{"titulo":"El lunes, en Python","etiqueta":"9 · Taller","idea":"Cada clase lleva su nombre, la hora a la que empieza y la hora a la que acaba. Cambia el `return clase[2]` por `return clase[1]` y vuelve a ejecutar.","archivo":"datos/14/taller.json","ejemplos":["aula"]}
```

## Conexiones

- **Probarlo todo** acierta siempre y cuesta carísimo. **Ser goloso** es baratísimo y a veces falla. Muchos algoritmos de este libro viven en medio.
- [El camino más corto](23-camino.md) de un mapa se busca siendo goloso, y [unir varios pueblos](24-unir.md) con el mínimo cable, también. En los dos casos hay una demostración detrás.
- Para coger siempre lo mejor hay que tenerlo a mano. De eso se encarga el [montón](19-monton.md).
- Cuando no la hay, se guarda lo ya calculado [para no repetirlo](15-memoria.md). Así se aciertan las monedas de 1, 3 y 4 sin pagar miles de millones de pasos.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"python","ruta":"/capitulos/funciones-valores","texto":"La regla es una función, y se le pasa a `sorted` con `key`."},{"libro":"ia","ruta":"/capitulos/elegir","texto":"Un modelo que escribe siempre la letra más probable también es goloso. Y acaba dando vueltas."},{"libro":"lean","ruta":"/capitulos/induccion","texto":"El «repite» de la demostración es una inducción. Aquí se escribe entera."},{"libro":"sql","ruta":"/capitulos/proyecto-academia","texto":"El horario de una academia, guardado en tablas."}]}
```

## La grieta

Un cajero solo tiene billetes de 20 y de 50. Pides 60 €.

El goloso da uno de 50. Faltan 10, y no hay billetes de 10. Con tres de 20 salía.

Aquí ya no es que gaste una moneda de más. **Hay solución, y no la encuentra.**

Y lo peor es que no lo dice. Ve al taller del apartado 6, escribe `print(cambio(60, [50, 20]))` y mira lo que devuelve: `[50]`. Tan tranquilo.

Antes de fiarte de un goloso, tres preguntas:

1. **¿Hay una demostración?** Si la hay, adelante.
2. Si no la hay, **¿lo has comparado con probarlo todo**, en casos pequeños?
3. **¿Qué pasa si falla?** Una moneda de más no es grave. Una clase sin aula, sí.

## Ejercicios

1. **El 10.** Con monedas de 1, 3 y 4, da 10 como lo haría el goloso. Luego, hazlo mejor.
2. **Al revés.** Escribe `cambio(8, [1, 2, 5, 10])`, con las monedas de menor a mayor. ¿Qué devuelve? ¿Por qué?
3. **Otro país.** Tiene monedas de 1, 7 y 10. ¿Hasta qué cantidad hay que probar? ¿Cuál es la primera en la que falla?
4. **El cajero.** Con billetes de 20 y de 50, ¿cuáles de estas cantidades saca bien el goloso: 80, 90, 100 y 110?
5. **Cinco clases.** A, de 9 a 12. B, de 11 a 13. C, de 12 a 14. D, de 13 a 16. E, de 15 a 17. ¿Cuántas caben con la regla de la que antes acaba? ¿Y con la más corta, si en los empates gana la que antes empieza?
6. **La mochila.** Caben 10 kg. Hay una cámara de 6 kg que vale 30 €, y dos libros de 5 kg que valen 20 € cada uno. Quieres llevarte lo que más valga. ¿Qué hace el goloso que coge siempre lo más caro?

::::{div}
:class: afondo

7. **La que más tarde empieza.** Es otra regla para el aula: coge la que más tarde empieza y repite. ¿Falla alguna vez?
8. **Las de siempre.** Explica por qué con monedas de 1, 2, 5 y 10 ser goloso no falla nunca, sin probar cantidad por cantidad. Pista: en un cambio con las menos monedas posibles, ¿puede haber dos de 5?
::::

## Solucionario

1. El goloso pone 4 + 4 + 1 + 1, que son cuatro. Mejor: 4 + 3 + 3, que son tres.
2. Devuelve ocho monedas de 1. La de 1 cabe siempre, así que el `while` no para hasta que no falta nada. El programa coge la primera que cabe. Es la más grande solo si la lista va de mayor a menor.
3. Hasta 16, porque 7 + 10 son 17. Falla por primera vez en el 14: el goloso pone 10 + 1 + 1 + 1 + 1, y bastaban 7 + 7.
4. Saca bien 90 (50 + 20 + 20) y 100 (50 + 50). En 80 pone 50 y 20, y se atasca a falta de 10: salía con cuatro de 20. En 110 pone dos de 50 y se atasca igual: salía con uno de 50 y tres de 20.
5. Con la que antes acaba caben tres: A, C y E. Con la más corta empatan B, C y E, a dos horas, y gana B, que empieza antes. Después solo queda sitio para E. Caben dos.
6. Coge la cámara. Le quedan 4 kg, y ya no cabe ningún libro: se lleva 30 €. Los dos libros pesan 10 kg justos y valen 40 €.

::::{div}
:class: afondo

7. No falla nunca. Es la misma regla vista en un espejo: si pasas el día al revés, como una película hacia atrás, la que más tarde empieza es la que antes acaba. Y de esa ya tenemos la demostración.
8. En un cambio con las menos monedas posibles no puede haber dos de 1, porque se cambian por una de 2. Ni dos de 5, que se cambian por una de 10. Ni tres de 2, que son una de 5 y una de 1. Ni dos de 2 con una de 1, que son una de 5. Así que, sin la de 10, lo máximo que se puede juntar es 5 + 2 + 2 = 9. Si hay que dar 10 o más, **la de 10 tiene que estar**. Con la de 5 pasa lo mismo: sin ella se llega como mucho a 2 + 2 = 4. Y sin la de 2, a 1. En cada paso, la moneda más grande que cabe está en el mejor cambio. Y lo que queda es el mismo problema, más pequeño.
::::
