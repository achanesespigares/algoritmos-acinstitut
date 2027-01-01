---
title: "El plano del metro"
subtitle: ¿Por dónde voy?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

El plano del metro miente. Las vías no son rectas, y las estaciones no están ahí.

Lo hizo así Harry Beck, que dibujaba circuitos eléctricos para el metro de Londres, [en 1933](https://tfl.gov.uk/corporate/about-tfl/culture-and-heritage/art-and-design/harry-becks-tube-map). Quitó todo lo que no hace falta para ir de un sitio a otro. Quedaron **puntos y líneas**.

## La pregunta

Estás en Faro y vas a Feria. **¿Cuál es el mejor camino?**

## La idea

A esa pregunta le falta un trozo. ¿El mejor **en qué**?

| Quieres | Cuentas | Cómo se hace |
|---|---|---|
| Menos paradas | Tramos | [Ola a ola](21-ola.md) |
| Menos minutos | Minutos | [El camino más corto](23-camino.md) |
| Menos transbordos | Cambios de línea | El mismo, contando otra cosa |

## Construcción

### 1 · Tres caminos

Es un metro inventado, con 14 estaciones y cuatro líneas. Cambiar de línea cuesta 4 minutos.

:::{tip} Predice
El camino con menos paradas, ¿será el más rápido?
:::

```{anywidget} ../widgets/metro.mjs
{"titulo":"De Faro a Feria","etiqueta":"1 · El plano","idea":"Los números son minutos. Elige qué cuentas. Para otro viaje, toca la salida y después la llegada.","sitios":{"Playa":[6,50,"b"],"Mercado":[27,50,"e"],"Plaza":[50,50,"c"],"Teatro":[71,50,"f"],"Hospital":[93,50,"a"],"Norte":[50,5,"i"],"Museo":[50,27,"i"],"Río":[50,74,"d"],"Puerto":[50,95,"d"],"Faro":[7,72,"b"],"Jardín":[66,14,"a"],"Campus":[79,30,"d"],"Feria":[27,92,"b"],"Estadio":[86,9,"a"]},"lineas":{"1":["Playa",1,"Mercado",3,"Plaza",1,"Teatro",5,"Hospital"],"2":["Norte",3,"Museo",3,"Plaza",4,"Río",1,"Puerto"],"3":["Faro",2,"Mercado",1,"Museo",3,"Jardín",2,"Campus"],"4":["Feria",4,"Río",5,"Teatro",2,"Campus",2,"Estadio"]},"cambio":4,"de":"Faro","a":"Feria"}
```

Salen tres caminos distintos. Con prisa, el de 22 minutos. Con maletas, el de un solo transbordo, aunque tarde uno más. **El algoritmo no sabe cuál quieres hasta que se lo dices.**

### 2 · Un punto por estación

Vamos a por los minutos. El programa del capítulo 23 no sabe nada de transbordos, así que se los sumamos: si llegas por una línea y sigues por otra, cuatro minutos más.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Un punto por estación","etiqueta":"2 · Taller","idea":"Son los minutos desde Faro. Pon `cambio = 0`: ¿acierta ahora?","archivo":"datos/30/taller.json","ejemplos":["torpe"]}
```

Dice 25. Y acabas de ver un camino de 22.

:::{tip} Predice
¿Dónde se ha equivocado? Mira qué pasa en Plaza.
:::

| Llegas a Plaza | En el minuto | Y para seguir por la línea 2 |
|---|---|---|
| Por la línea 1 | **9** | Cambias: sales en el 13 |
| Por la línea 2 | 10 | No te mueves: sales en el **10** |

Por la 1 se llega antes. El programa cierra Plaza con un 9 y tira la otra llegada. Pero la otra **ya iba en el tren bueno**.

«Estar en Plaza» no es una situación. Son dos.

### 3 · Un punto por andén

Ya sabías que [un punto puede ser una situación](20-dibujar.md). Aquí, la estación **y la línea**. El transbordo pasa a ser un tramo más, de 4 minutos, entre dos andenes:

```python
mapa = {}
def une(a, b, minutos):
    mapa.setdefault(a, []).append((b, minutos))
    mapa.setdefault(b, []).append((a, minutos))

for linea, l in lineas.items():
    for i in range(0, len(l) - 2, 2):
        une((l[i], linea), (l[i + 2], linea), l[i + 1])
for a in list(mapa):
    for b in list(mapa):
        if a[0] == b[0] and a[1] < b[1]:
            une(a, b, cambio)
```

```{anywidget} ../widgets/taller.mjs
{"titulo":"Un punto por andén","etiqueta":"3 · Taller","idea":"Sube `cambio` a 6, y salen 25 minutos. ¿Por cuál de los tres caminos?","archivo":"datos/30/taller.json","ejemplos":["metro"]}
```

**22.** La función `corto` es la del capítulo 23, sin tocar una letra. Lo que estaba mal era el dibujo.

::::{div}
:class: afondo

### La que no puede cerrar

Quien dirige el metro pregunta otra cosa: si se inunda una estación, ¿quién se queda sin tren? Se borra ese punto, y se mira [hasta el fondo](22-fondo.md) en cuántos trozos queda el plano.

:::{tip} Predice
Plaza está justo en el centro. ¿Qué pasará si cierra?
:::

```{anywidget} ../widgets/metro.mjs
{"titulo":"Estación cerrada","etiqueta":"A fondo · Los cierres","idea":"Toca una estación para cerrarla.","obras":true,"sitios":{"Playa":[6,50,"b"],"Mercado":[27,50,"e"],"Plaza":[50,50,"c"],"Teatro":[71,50,"f"],"Hospital":[93,50,"a"],"Norte":[50,5,"i"],"Museo":[50,27,"i"],"Río":[50,74,"d"],"Puerto":[50,95,"d"],"Faro":[7,72,"b"],"Jardín":[66,14,"a"],"Campus":[79,30,"d"],"Feria":[27,92,"b"],"Estadio":[86,9,"a"]},"lineas":{"1":["Playa",1,"Mercado",3,"Plaza",1,"Teatro",5,"Hospital"],"2":["Norte",3,"Museo",3,"Plaza",4,"Río",1,"Puerto"],"3":["Faro",2,"Mercado",1,"Museo",3,"Jardín",2,"Campus"],"4":["Feria",4,"Río",5,"Teatro",2,"Campus",2,"Estadio"]},"cambio":4,"de":"Faro","a":"Feria"}
```

**Plaza puede cerrar, y nadie se queda sin metro**: se le puede dar la vuelta. Mercado y Río, que no están en el centro, dejan sueltas a dos cada una. En un dibujo, lo importante no es lo que está en medio. Es lo que no tiene otro camino.

::::

## Conexiones

- La ola y el camino más corto ya los tenías. Lo que has puesto tú es **qué es un punto**.

Y el libro entero cabe en ocho preguntas. Delante de un problema nuevo, hazlas por este orden:

| | Pregunta | Dónde |
|---|---|---|
| **1** | ¿Qué me piden, exactamente? | [1](01-pregunta.md) |
| **2** | ¿Puedo probarlo todo? ¿Cuántos pasos son? | [2](02-pasos.md), [3](03-todo.md) |
| **3** | ¿Se parte en trozos? ¿Se repiten? | [10](10-partir.md), [15](15-memoria.md) |
| **4** | ¿Basta con elegir lo mejor cada vez? | [14](14-goloso.md) |
| **5** | ¿Qué voy a buscar muchas veces? | [18](18-cajones.md), [19](19-monton.md) |
| **6** | ¿Son puntos y líneas? ¿Qué es un punto? | [20](20-dibujar.md) |
| **7** | ¿Es de los difíciles? ¿Me vale uno muy bueno? | [25](25-dificil.md), [26](26-casi.md) |
| **8** | ¿Cómo sé que está bien? | [4](04-siempre.md) |

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"sage","ruta":"/capitulos/grafos","texto":"Dos planos dibujados de manera distinta que son el mismo."}]}
```

## La grieta

Tu plano busca lo mejor **para uno**. ¿Y si todos llevan el mismo plano?

Sal a la calle. Cada mañana, 4000 coches van de un lado a otro. Dos calles se atascan: tardan un minuto por cada 100 coches. Dos son anchas: 45 minutos, vaya quien vaya. Y el ayuntamiento abre un atajo.

:::{tip} Predice
Con una calle más, ¿cuánto tiempo se ahorra cada uno?
:::

```{anywidget} ../widgets/atajo.mjs
{"titulo":"La calle nueva","etiqueta":"La grieta","idea":"Abre el atajo y espera a que cada coche elija. Después, cambia cuántos hay.","coches":4000,"ancha":45}
```

Nadie ahorra nada. **Todos tardan 15 minutos más**, y el que se sale del atajo pierde otros cinco. Lo publicó Dietrich Braess [en 1968](https://supernet.isenberg.umass.edu/braess/paradox-original.pdf).

El algoritmo del camino más corto ha contestado bien 4000 veces. Pero la pregunta era otra. No era cuál es el mejor camino para mí, sino **cómo nos repartimos**.

Es lo primero que decía este libro, y lo último: antes de buscar la respuesta, mira bien [qué te están pidiendo](01-pregunta.md).

## Ejercicios

1. **A mano.** ¿Cuánto se tarda de Norte a Hospital, con el transbordo?
2. **Cuéntalos.** Son 14 estaciones. ¿Cuántos andenes hay en el dibujo nuevo? ¿Y cuántos tramos de transbordo?
3. **Dos puertas.** El programa sale de Faro, que solo tiene una línea. Plaza tiene dos. ¿Desde qué punto sales?
4. **Con silla de ruedas.** Solo hay ascensor entre andenes en Museo, Campus y Río. ¿Qué quitas del dibujo? ¿Sigue valiendo el camino de 22 minutos?
5. **El que tarda en pasar.** Por la línea 4 pasa un tren cada 10 minutos, y por las demás, cada 2. ¿Dónde lo metes?
6. **Menos coches.** Con 2000 coches, ¿el atajo ayuda o estorba?

::::{div}
:class: afondo

7. **¿Desde cuántos?** Con hasta 4500 coches, todos usan el atajo. ¿A partir de cuántos empieza a estorbar?
8. **Dos como mucho.** Tu billete solo deja hacer dos transbordos. ¿Qué es ahora un punto?

::::

## Solucionario

1. 16 minutos: 6 hasta Plaza, 4 de cambiar, y 6 por la línea 1.
2. Hay 20 andenes: cuatro líneas de cinco. Tramos de transbordo, 6, uno por cada estación con dos líneas.
3. Desde un punto nuevo, «la calle», unido a los dos andenes con 0 minutos y solo de ida.
4. Los transbordos de las otras tres: Mercado, Plaza y Teatro. El de 22 sigue valiendo, porque cambia en Museo y en Río.
5. En el transbordo. Lo que cuesta cambiar depende de **a qué línea** cambias: de media esperas la mitad, 5 minutos para la 4 y 1 para las demás, y súmale andar.
6. Ayuda: de 55 minutos a 40.

::::{div}
:class: afondo

7. De 3000. Con el atajo se tarda un minuto por cada 50 coches. Sin él, uno por cada 200, más 45. Con 3000, las dos cuentas dan 60.
8. La estación, la línea y cuántos transbordos llevas: 0, 1 o 2. Son 60 puntos, y del que lleva 2 no sale ningún tramo de transbordo.

::::
