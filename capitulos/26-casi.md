---
title: "Casi lo mejor"
subtitle: ¿Y si me conformo con uno muy bueno?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Tienes 50 recados y quieres la vuelta más corta. Sales dentro de un minuto.

Probar todos los órdenes no es una opción: son un número de 63 cifras. Pero nadie te ha pedido la mejor. Te han pedido **salir ya, con una buena**.

## La pregunta

**¿Cómo se encuentra algo muy bueno sin encontrar lo mejor?** ¿Y cómo sabes que es muy bueno?

## La idea

| Qué haces | Qué te preguntas |
|---|---|
| **Empieza con algo** | ¿Qué saldría siendo goloso? |
| **Mejóralo** | ¿Hay un cambio pequeño que lo deje mejor? Otra vez, hasta que no haya |
| **Ponle un límite** | ¿Cuánto mide, **como poco**, el mejor? |

Sin lo tercero no sabes si has terminado o si te has rendido.

## Construcción

### 1 · Descruzar

:::{tip} Predice
Ir siempre al sitio más cercano parece sensato. ¿Cuánto más largo saldrá que el mejor?
:::

```{anywidget} ../widgets/recados.mjs
{"titulo":"Cincuenta recados","etiqueta":"1 · El mapa","idea":"Empieza por «El más cercano». Después, descruza paso a paso.","sitios":[[45,23],[54,87],[10,13],[72,16],[50,78],[11,68],[31,8],[15,59],[57,12],[34,15],[74,58],[11,76],[19,32],[84,84],[78,11],[77,78],[41,57],[22,73],[43,75],[91,27],[28,51],[95,12],[83,30],[67,91],[50,42],[35,27],[93,35],[67,47],[61,40],[57,25],[66,57],[9,89],[77,44],[47,92],[67,78],[77,91],[95,53],[89,48],[82,18],[31,40],[54,54],[25,61],[59,74],[39,94],[14,26],[4,22],[20,92],[91,75],[85,55],[18,47]],"mejor":575}
```

Yendo siempre al más cercano salen 747 km. Al principio va muy bien. Al final hay que volver a por los que se quedaron lejos.

Dos líneas que se cruzan siempre se pueden cambiar por otras dos más cortas. Son las diagonales de un cuadrilátero, y **dos lados enfrentados miden menos que las dos diagonales**.

Con 12 cambios se queda en 604. El mejor mide **575**. Te pasas en un 5 %.

### 2 · El programa

Coge un trozo de la ruta y dale la vuelta. ¿Queda más corta? Te la quedas. Y otra vez, hasta que ninguna vuelta ayude:

```python
def descruza(ruta):
    mejora = True
    while mejora:
        mejora = False
        for i in range(1, len(ruta)):
            for j in range(i + 1, len(ruta)):
                otra = ruta[:i] + ruta[i:j + 1][::-1] + ruta[j + 1:]
                if largo(otra) < largo(ruta) - 0.001:
                    ruta, mejora = otra, True
    return ruta
```

```{anywidget} ../widgets/taller.mjs
{"titulo":"Dieciséis recados","etiqueta":"2 · Taller","idea":"Cambia los sitios de la lista, o añade alguno más.","archivo":"datos/26/taller.json","ejemplos":["ruta"]}
```

Son 31 066 pasos. Probar todos los órdenes serían 653 837 184 000 recorridos.

¿Y es casualidad? Hemos inventado 30 mapas de cada tamaño, y hemos calculado el mejor de verdad con un programa especializado. Esto es lo que miden de más:

| Sitios | El más cercano | Descruzando | Las veces que da con el mejor |
|---|---|---|---|
| 10 | 11,4 % | 0,3 % | 25 de 30 |
| 20 | 17,4 % | 1,4 % | 17 de 30 |
| 50 | 23,7 % | 2,8 % | Ninguna |
| 100 | 24,5 % | **4,5 %** | Ninguna |

### 3 · ¿Cuánto me falta?

Para saber que estás cerca no hace falta conocer el mejor. Basta con un número del que **ni el mejor pueda bajar**.

```{anywidget} ../widgets/cajas.mjs
{"titulo":"La mudanza","etiqueta":"3 · Las cajas","idea":"En cada caja caben 10 kg. Mételo todo en las menos posibles.","cosas":[2,5,2,3,2,1,6,2,7,5,7,6],"cabe":10}
```

Por orden salen 7 cajas. Empezando por las que más pesan, 5.

¿Se podrá con 4? No: todo pesa 48 kg, y en cuatro caben 40. **Sin probar nada más, ya sabes que es lo mejor.**

En los recados, el límite es [el cable](24-unir.md). Un recorrido también une todos los sitios, así que no puede medir menos que el cable mínimo: 520 km. Con 604, y sin saber cuál es el mejor, ya sabes que te pasas en un 17 % como mucho.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Las cajas, en Python","etiqueta":"3 · Taller","idea":"Cambia lo que pesan las cosas. ¿Cuándo no gana empezar por las grandes?","archivo":"datos/26/taller.json","ejemplos":["cajas"]}
```

::::{div}
:class: afondo

### Como mucho, el doble

Recorre el cable entero, yendo y volviendo por cada tramo. Pasas por todos los sitios, y andas el doble que el cable.

Ahora sáltate los sitios repetidos, yendo recto al siguiente. Solo puedes acortar. Como el cable no mide más que el mejor, **te sale un recorrido de como mucho el doble que el mejor**. En cualquier mapa, y sin probar nada.

En 1976 se consiguió bajar del doble a una vez y media. En 2020, tres investigadores [lo bajaron un poco más](https://arxiv.org/abs/2007.01409). Lo que garantizan es una mejora de 10⁻³⁶: un cero, una coma, 35 ceros y un 1.

::::

## Conexiones

- Empezar con algo es ser [goloso](14-goloso.md). Aquí no importa que se equivoque, porque después se arregla.
- El límite «como poco» ya lo usaste para [podar](13-podar.md): es lo mismo, mirado desde el otro lado.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"ia","ruta":"/capitulos/recta","texto":"Bajar una montaña con niebla, notando solo la cuesta que tienes bajo los pies."},{"libro":"librerias","ruta":"/capitulos/scipy","texto":"Buscar el punto más bajo de una curva que tiene dos hoyos."}]}
```

## La grieta

«Ya no queda ningún cambio que lo mejore.» Suena a que es el mejor. Y no lo es: mide 604, y hay uno de 575.

```{anywidget} ../widgets/hoyos.mjs
{"titulo":"La bola","etiqueta":"La grieta","idea":"Toca el terreno para soltar la bola. Solo sabe bajar.","alturas":[66,54,40,31,29,35,46,58,66,67,62,53,46,43,46,54,62,66,64,53,38,23,14,12,19,30,42,50,52,48,42,39,40,48,60,71,78,77,68,54]}
```

La bola se para en el primer hoyo, porque a los dos lados sube. **Desde dentro, un hoyo cualquiera y el más hondo se ven igual.**

¿Y si empiezas desde muchos sitios? Ayuda. Con los 50 recados hemos descruzado mil órdenes al azar. El más corto ha salido de 577 km. **Ninguno ha llegado a 575.**

A veces, para mejorar, primero hay que empeorar un poco. De eso va [el capítulo siguiente](27-azar.md).

## Ejercicios

1. **A mano.** Cuatro recados en las esquinas de un rectángulo de 3 por 4. Vas por las dos diagonales y los dos lados de 3. ¿Cuánto mide? ¿Y descruzado?
2. **Como mucho.** Tu recorrido mide 300 km, y el cable, 250. ¿Cuánto te puedes estar pasando?
3. **Un límite malo.** Trece cosas de 6 kg, en cajas de 10. ¿Cuántas cajas hacen falta según el peso? ¿Y de verdad?
4. **¿Te conformas?** ¿En cuáles sirve uno casi bueno? a) La ruta de un repartidor. b) Un sudoku. c) La clave de un candado. d) Llenar un camión.
5. **Tres veces.** En el mapa, pulsa «Un orden cualquiera» y «Descruzar todo». Repítelo. ¿Sale siempre lo mismo?
6. **Sentido único.** Si las calles son de una sola dirección, ¿sigue valiendo lo de dar la vuelta a un trozo?

::::{div}
:class: afondo

7. **Aviones.** En vez de kilómetros cuentas lo que cuestan los billetes. ¿Sigue garantizado lo del doble?
8. **A medio llenar.** Metes cada cosa en la primera caja en la que cabe. ¿Puede haber dos cajas llenas solo hasta la mitad? ¿Qué garantiza eso?

::::

## Solucionario

1. Con las diagonales, 5 + 5 + 3 + 3 = 16. Por los lados, 3 + 4 + 3 + 4 = 14.
2. Un 20 % como mucho: 300 entre 250 es 1,2, y el mejor no baja de 250.
3. Pesan 78 kg: ocho cajas. Pero dos no caben juntas, así que son trece. El límite es verdad, y está muy lejos.
4. En la a y en la d. Un sudoku casi bien está mal, y una clave casi buena no abre.
5. No. Cada comienzo acaba en un hoyo. En nuestros mil, entre 577 y 690 km.
6. No tal cual. Al revés, ese trozo puede ser más largo, o no poderse hacer. Hay que volver a medirlo entero.

::::{div}
:class: afondo

7. No. La garantía necesita que ir recto no salga peor que dar un rodeo, y un vuelo directo puede costar más que dos con escala.
8. No: lo de la segunda habría cabido en la primera. Todas menos una pasan de la mitad, así que nunca gastas más del doble de las necesarias.

::::
