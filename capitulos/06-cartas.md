---
title: "Ordenar como ordenas las cartas"
subtitle: ¿Por qué tarda tanto?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Te reparten seis cartas. Coges una. Luego otra, y la metes en su sitio. Luego otra.

Nadie te lo ha enseñado. Casi todo el mundo ordena así, y **funciona siempre**.

## La pregunta

Con seis cartas no cuesta nada. Con un millón de datos tardaría casi un día. **¿Dónde se va el tiempo?**

## La idea

| Con las cartas | En una lista |
|---|---|
| Lo que llevas en la mano | El principio de la lista, que ya está ordenado |
| La carta nueva | El siguiente dato |
| Hacerle sitio | Correr un puesto todos los que son mayores |

Encontrar el hueco no es lo caro. **Lo caro es hacer sitio.**

## Construcción

### 1 · La mano

:::{tip} Predice
Cada vez que entra una carta, las que van detrás se corren un puesto. En total, ¿cuántas se correrán con estas seis?
:::

```{anywidget} ../widgets/mano.mjs
{"titulo":"Seis cartas","etiqueta":"1 · La mano","idea":"Toca la carta delante de la que va la nueva. Lo rosa es lo que se ha corrido.","cartas":[7,3,9,4,8,2]}
```

Son 9. Y más de la mitad por culpa del 2: llega el último, y tiene que pasar por delante de las otras cinco.

El programa hace lo mismo que tú:

```python
def ordena(cartas):
    for i in range(1, len(cartas)):
        carta = cartas[i]
        j = i
        while j > 0 and cartas[j - 1] > carta:
            cartas[j] = cartas[j - 1]
            j = j - 1
        cartas[j] = carta
```

Su promesa: **al acabar cada vuelta, las primeras cartas están ordenadas entre sí**. Cuando la última vuelta acaba, las primeras son todas. Se llama ordenar por **inserción**.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Las cartas, en Python","etiqueta":"1 · Taller","idea":"Prueba con la mano ya ordenada, y con la mano al revés. Mira los pasos.","archivo":"datos/06/taller.json","ejemplos":["cartas"]}
```

### 2 · Los cruces

Hay una manera de saber cuánto va a costar sin ordenar nada.

:::{tip} Predice
Arriba, las cartas como te las dan. Abajo, ordenadas. Une cada una con su sitio. ¿Cuántas veces se cruzan las líneas?
:::

```{anywidget} ../widgets/cruces.mjs
{"titulo":"Cuenta los cruces","etiqueta":"2 · El dibujo","idea":"Cada punto es un cruce. Toca una carta de arriba para cambiarla por la de su derecha.","cartas":[7,3,9,4,8,2]}
```

Otra vez 9, y no es casualidad. Hay un cruce **por cada pareja que está al revés**. Correr una carta pone en orden una de esas parejas, y solo una. Así que hay que correr tantas cartas como cruces haya.

Hasta se puede escribir la cuenta: con n cartas son **5n − 4 pasos, más 3 por cada cruce**.

### 3 · El doble de cartas

| Cartas | Ya ordenadas | Al azar, de media | Al revés |
|---|---|---|---|
| 100 | 496 pasos | 7921 pasos | 15 346 pasos |
| 200 | 996 pasos | 30 846 pasos | 60 696 pasos |
| 400 | 1996 pasos | 121 696 pasos | 241 396 pasos |

Mira las columnas de arriba abajo. Ordenadas, los pasos se doblan. Revueltas, **se multiplican por cuatro**: es la familia cuadrática del [capítulo 2](02-pasos.md).

Con un millón de cartas al azar son casi 21 horas, a diez millones de pasos por segundo.

::::{div}
:class: afondo

### Con vecinas no hay manera

¿Y si es que el método es malo, y hay otro mejor? Mira el dibujo de los cruces.

Cambiar dos cartas vecinas quita **un cruce como mucho**. Con n cartas hay n·(n − 1)/2 parejas, y al azar la mitad está al revés. Así que cualquier método que solo cambie vecinas hace, de media, n·(n − 1)/4 cambios. Cualquiera, también los que aún no se han inventado.

Por eso la *burbuja*, el otro método famoso, no es más rápida: también cambia vecinas.

Ya sabemos lo que hay que hacer para ir más deprisa: **mandar las cartas lejos de un salto**.
::::

### 4 · Casi en orden

Tienes una lista de 1000 alumnos, en orden. Llega uno nuevo, que va justo por la mitad.

Son 500 cruces, y las cartas acaban en 6501 pasos. El método rápido del capítulo siguiente necesita 29 786 para la misma lista. No se entera de que ya estaba casi todo hecho.

**El método lento gana cuando queda poco por ordenar.** No hay métodos buenos y malos: hay métodos para cada caso.

## Conexiones

- La promesa de cada vuelta es un invariante, como los del [capítulo 4](04-siempre.md).
- [Ordenar mezclando](07-mezcla.md) es mandar los datos lejos de un salto.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"python","ruta":"/capitulos/listas-a-fondo","texto":"`sort` o `sorted`: cuál cambia tu lista y cuál te da otra."},{"libro":"sql","ruta":"/capitulos/ordenar","texto":"Pedir un orden sin decir cómo se hace."},{"libro":"c","ruta":"/capitulos/qsort","texto":"Ordenar lo que quieras, si dices quién va antes."}]}
```

## La grieta

Python ordena muy bien. Pídele que ordene cuatro nombres:

```python
print(sorted(["Nora", "nuria", "Ángel", "Zoe"]))
```

Sale `['Nora', 'Zoe', 'nuria', 'Ángel']`. Y con `sorted(["10", "9", "2"])` sale `['10', '2', '9']`.

El método no se ha equivocado. Ha puesto cada cosa en su sitio **según el orden que tiene el ordenador**: primero las mayúsculas, luego las minúsculas, y las letras con tilde al final. Y un `"10"` entre comillas es un texto, que empieza por 1.

Ordenar son dos cosas: cómo se mueven los datos, y **quién va antes que quién**. Lo primero te lo dan hecho. Lo segundo lo tienes que decir tú.

## Ejercicios

1. **A mano.** Ordena 5, 1, 4, 2, 3 metiendo cada carta en su sitio. ¿Cuántas se corren? ¿Cuántos pasos da el programa?
2. **Al revés.** Diez cartas, de mayor a menor. ¿Cuántos cruces hay? ¿Y con cien?
3. **Todas iguales.** Ocho cartas con el mismo número. ¿Cuántas se corren? ¿Y si en el programa cambias `>` por `>=`?
4. **Al contrario.** Una mano de 20 cartas ha costado 156 pasos. ¿Cuántos cruces tenía?
5. **La más pequeña primero.** Otro método: busca la más pequeña y ponla la primera; luego, la más pequeña de las que quedan, y así. ¿Cuántas comparaciones hace con 10 cartas? ¿Y si ya estaban ordenadas?
6. **Las notas.** `sorted(["9.5", "10", "7"])`. ¿Qué sale? ¿Qué le falta al programa?

::::{div}
:class: afondo

7. **Casi al revés.** Con seis cartas caben 15 cruces. ¿De cuántas maneras se pueden poner para que haya 14?
8. **Por mitades.** El hueco de la carta nueva se puede buscar como en el [capítulo 5](05-mitades.md). ¿Se hacen menos comparaciones? ¿Deja de ser cuadrático?
::::

## Solucionario

1. Se corren 6: una al entrar el 1, una con el 4, dos con el 2 y dos con el 3. Son 5·5 − 4 + 3·6 = 39 pasos.
2. Con diez, 45: todas las parejas. Con cien, 4950.
3. Ninguna, y son 36 pasos. Con `>=` se corren todas las que pueden, 28, para nada: 120 pasos.
4. 20 cruces. Sin cruces serían 5·20 − 4 = 96 pasos. Sobran 60, a 3 por cruce.
5. 9 + 8 + … + 1 = 45. Y si ya estaban ordenadas, las mismas 45: no se entera.
6. `['10', '7', '9.5']`. Son textos. Falta convertirlos en números antes de comparar: `sorted(notas, key=float)`.

::::{div}
:class: afondo

7. De 5 maneras. Se ponen al revés y se cambian dos vecinas, para quitar un solo cruce. Con seis cartas hay cinco parejas de vecinas.
8. Muchas menos comparaciones, sí. Pero hay que correr las mismas cartas, una por cruce. Sigue siendo cuadrático.
::::
