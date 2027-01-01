---
title: "Unirlo todo por menos"
subtitle: ¿Cuánto cable hace falta?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

Este capítulo entero es «A fondo». Si vas por la ruta base, quédate con una frase: **para unirlo todo con lo mínimo, coge los tramos del más corto al más largo, y pon solo los que unan dos grupos que estaban sueltos**.

## Punto de partida

Ocho pueblos, y ninguno tiene fibra. Hay trece sitios por donde se puede llevar el cable, unos más largos que otros.

No hace falta unir cada pueblo con todos los demás. Basta con que se pueda llegar de cualquiera a cualquiera, aunque sea pasando por otros.

## La pregunta

**¿Qué tramos pones para gastar el mínimo cable?**

## La idea

Si dos pueblos ya están unidos, aunque sea dando un rodeo, otro cable entre ellos sobra. Así que **nunca hagas un círculo**.

| El tramo más corto que quede | Qué haces |
|---|---|
| Une dos grupos que estaban sueltos | **Se pone** |
| Une dos pueblos que ya lo estaban | Se salta |

Cada tramo que pones deja un grupo menos. Con ocho pueblos son siempre **siete tramos**.

## Construcción

### 1 · El cable

:::{tip} Predice
Inténtalo tú primero. ¿En cuántos kilómetros te quedas?
:::

```{anywidget} ../widgets/cable.mjs
{"titulo":"Ocho pueblos","etiqueta":"1 · El cable","idea":"Toca los kilómetros de un tramo para ponerlo. Después, mira cómo lo hace «Siempre el más corto».","pueblos":{"Alba":[9,32],"Brisa":[33,9],"Cala":[63,9],"Duna":[91,28],"Era":[37,47],"Faro":[66,45],"Gala":[20,88],"Hoya":[78,88]},"tramos":[["Alba","Brisa",7],["Alba","Era",8],["Alba","Gala",14],["Brisa","Cala",9],["Brisa","Era",10],["Cala","Duna",11],["Cala","Faro",12],["Duna","Faro",6],["Era","Faro",5],["Era","Gala",13],["Faro","Hoya",15],["Gala","Hoya",18],["Duna","Hoya",16]]}
```

Hay 576 maneras de unirlos con siete tramos. La peor gasta 98 km. La mejor, **63**, y es la que sale cogiendo siempre el más corto.

### 2 · ¿Por qué aquí no falla?

Con las monedas, el [goloso](14-goloso.md) se equivocaba. Aquí no, y se puede demostrar.

Mira un grupo cualquiera de pueblos. Por algún sitio tendrá que unirse al resto. **El tramo más corto que sale de él siempre vale.**

¿Y si alguien trae una solución que no lo usa? Ponlo. Ahora hay un círculo, así que el grupo sale por dos sitios. Quita el otro, que es igual de largo o más. Sigue todo unido, y no has gastado más.

Cada tramo que pone el goloso es justo ese: el más corto que sale de alguno de los dos grupos que une.

### 3 · El programa

Ordenar es fácil. Lo difícil es contestar deprisa a «¿estos dos ya estaban unidos?».

Cada grupo tiene un **jefe**. Cada pueblo apunta a otro, ese a otro, y al final está el jefe. Dos pueblos están unidos si llegan al mismo:

```python
def cable(pueblos, tramos):
    jefe = {pueblo: pueblo for pueblo in pueblos}
    def grupo(pueblo):
        while jefe[pueblo] != pueblo:
            pueblo = jefe[pueblo]
        return pueblo
    puestos = []
    for km, a, b in sorted(tramos):
        if grupo(a) != grupo(b):
            jefe[grupo(a)] = grupo(b)
            puestos.append((km, a, b))
    return puestos
```

Unir dos grupos es una sola línea: el jefe de uno pasa a apuntar al del otro.

```{anywidget} ../widgets/taller.mjs
{"titulo":"El cable, en Python","etiqueta":"3 · Taller","idea":"Cambia los kilómetros de un tramo, o quita alguno.","archivo":"datos/24/taller.json","ejemplos":["cable"]}
```

### 4 · Probarlas todas

Si se pudiera llevar cable entre dos pueblos cualesquiera:

| Pueblos | Tramos posibles | Maneras de unirlos |
|---|---|---|
| 5 | 10 | 125 |
| 10 | 45 | 100 000 000 |
| 20 | 190 | **262 144 trillones** |

Con veinte pueblos, el goloso ordena 190 tramos y los mira una vez.

El problema es de verdad. Otakar Borůvka lo resolvió [en 1926](https://mathshistory.st-andrews.ac.uk/Biographies/Boruvka/): se lo había propuesto un amigo que trabajaba en una eléctrica de Moravia.

## Conexiones

- El laberinto de [Hasta el fondo](22-fondo.md) también une todas las salas sin que sobre un tabique. Allí se elegía al azar. Aquí, lo más corto.
- Si paras antes del final, cuando quedan tres grupos, tienes los pueblos repartidos en tres zonas: los cercanos, juntos.

## La grieta

De Cala a Duna hay un tramo directo de 11 km. El goloso lo ha saltado, porque ya estaban unidos.

Por el cable, un mensaje de Cala a Duna pasa por Brisa, Alba, Era y Faro. Son **35 km**.

Lo mínimo para **unirlos a todos** no es lo mínimo para **ir de uno a otro**. Son dos preguntas distintas, y la segunda es la del [capítulo anterior](23-camino.md).

Y hay algo peor. Corta el cable entre Era y Faro: Faro, Duna y Hoya se quedan aislados de los demás. Sin tramos de sobra, cualquier avería parte la red. Por eso las redes de verdad gastan un poco más, **y hacen círculos a propósito**.

## Ejercicios

1. **Treinta.** Para unir 30 pueblos, ¿cuántos tramos hacen falta?
2. **Ya había uno.** Entre Gala y Hoya ya hay un cable puesto, y es gratis. ¿Cuántos kilómetros hay que añadir?
3. **Más caro.** El tramo de Era a Faro sube de 5 a 20 km. ¿Cuánto cable hace falta ahora?
4. **Empate.** Si hay tramos igual de largos, ¿puede haber dos soluciones distintas? ¿Y con distintos kilómetros?
5. **Tres centrales.** En tres de los ocho pueblos hay una central, y a cada uno le basta con llegar a alguna. ¿Cuántos tramos pones?
6. **Al revés.** ¿Cómo encontrarías la manera más cara?

::::{div}
:class: afondo

7. **Todos a la vez.** Cada pueblo elige el tramo más corto que sale de él, todos al mismo tiempo. ¿Qué tramos se ponen? ¿Qué falta?
8. **Jefes en fila.** Si cada jefe tiene encima otro jefe, subir puede ser largo. ¿Cómo lo acortarías?

::::

## Solucionario

1. Son 29: cada tramo deja un grupo menos, y hay que pasar de 30 a 1.
2. Con 48. Hoya ya está unida a Gala, y el tramo de 15 no hace falta.
3. Son 69. El tramo de Cala a Duna, de 11, ocupa su lugar.
4. Distintas, sí. Con distintos kilómetros, no: las dos serían la mínima.
5. Con 5. Empiezas con ocho grupos y acabas con tres, uno por central.
6. Ordenando del más largo al más corto. Sale la de 98 km.

::::{div}
:class: afondo

7. Alba y Brisa eligen el mismo, el de 7. Era y Faro, el de 5. Duna el de 6, Cala el de 9, Gala el de 13 y Hoya el de 15. Son seis tramos y quedan dos grupos. En la segunda vuelta los une el de 8. Así lo hacía Borůvka.
8. Cada vez que subas, apunta directamente al jefe de arriba a todos los que te encuentres por el camino. La siguiente vez estarán a un paso.

::::
