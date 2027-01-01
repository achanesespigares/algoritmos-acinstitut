---
title: "El camino más corto"
subtitle: ¿Y si unas calles son más largas que otras?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Le pides al móvil cómo ir a la estación. Tarda un segundo y contesta: 17 minutos, por aquí.

No ha probado todos los caminos. En un barrio de ocho sitios ya hay 16. En una ciudad no acabaría nunca.

## La pregunta

La [ola](21-ola.md) cuenta calles, y unas son más largas que otras. **¿Cómo se está seguro de que no hay un camino mejor?**

## La idea

Suelta agua en la puerta de tu casa. Corre por todas las calles a la vez, a la misma velocidad. El primer sitio que moja es el más cercano. El segundo, el siguiente.

No hace falta agua. Basta con llevar la cuenta de cada sitio:

| | Qué sabes |
|---|---|
| **Sin ver** | Nada todavía |
| **Pendiente** | Un camino. Quizá haya otro mejor |
| **Cerrado** | El mejor. Ya no cambia |

**Cierra siempre el pendiente más cercano**, y desde él mira si mejoran sus vecinos.

## Construcción

### 1 · De casa a la estación

:::{tip} Predice
De casa a la plaza hay una calle directa, de 9 minutos. ¿Es el camino más corto?
:::

```{anywidget} ../widgets/corto.mjs
{"titulo":"De casa a todas partes","etiqueta":"1 · El barrio","idea":"Los números de las calles son minutos. Con «Predicción», di tú cuál se cierra.","sitios":{"Casa":[9,52],"Parque":[31,14],"Mercado":[27,88],"Plaza":[48,50],"Escuela":[63,12],"Museo":[70,88],"Puerto":[76,52],"Estación":[92,24]},"calles":[["Casa","Parque",4],["Casa","Mercado",3],["Casa","Plaza",9],["Parque","Plaza",3],["Parque","Escuela",7],["Mercado","Plaza",5],["Mercado","Museo",9],["Plaza","Escuela",5],["Plaza","Puerto",6],["Museo","Puerto",3],["Escuela","Estación",12],["Puerto","Estación",4]],"inicio":"Casa"}
```

La plaza ha tardado en cerrarse. Primero valía 9, después 8, por el mercado, y al final 7, por el parque.

La estación empezó valiendo 23 y acabó en **17**.

### 2 · Por qué se puede cerrar

Acabas de cerrar el pendiente más cercano. ¿Y si había otro camino mejor hasta él?

Ese camino tendría que pasar antes por **otro pendiente**. Y todos los demás están igual de lejos o más. Solo por llegar hasta allí ya has gastado lo mismo.

### 3 · El programa

Coger siempre el más cercano es trabajo para un [montón](19-monton.md):

```python
import heapq

def corto(mapa, inicio):
    mejor = {}
    pendientes = [(0, inicio)]
    while pendientes:
        minutos, aqui = heapq.heappop(pendientes)
        if aqui not in mejor:
            mejor[aqui] = minutos
            for otro, cuesta in mapa[aqui]:
                heapq.heappush(pendientes, (minutos + cuesta, otro))
    return mejor
```

Cuando un sitio mejora, no se toca lo que había dentro del montón. Se mete otra vez, y la cuenta vieja se descarta al salir: `if aqui not in mejor`.

```{anywidget} ../widgets/taller.mjs
{"titulo":"El barrio, en Python","etiqueta":"3 · Taller","idea":"Pon obras: sube los minutos de una calle y mira qué sitios lo notan.","archivo":"datos/23/taller.json","ejemplos":["corto"]}
```

Es de Edsger Dijkstra. En 1956 había que enseñar al público un ordenador nuevo, y buscó [un problema que entendiera cualquiera](https://mathshistory.st-andrews.ac.uk/Biographies/Dijkstra/): ir de una ciudad de los Países Bajos a otra. Puso 64 ciudades.

### 4 · ¿Hacía falta el montón?

Se puede hacer sin él, mirando cada vez todos los pendientes. Estas son las comparaciones, en mapas al azar:

| Sitios | Carreteras | Mirándolos todos | Con un montón |
|---|---|---|---|
| 100 | 199 | 2468 | 3248 |
| 1000 | 1999 | 254 597 | 46 221 |
| 10 000 | 19 999 | 25 922 488 | **595 928** |

Con cien sitios, el montón estorba. Con diez mil, hace cuarenta veces menos trabajo.

::::{div}
:class: afondo

### Con brújula

El agua corre hacia todas partes, también hacia donde no quieres ir. Pero sabes dónde está la salida.

Al elegir, no mires solo **lo que llevas andado**. Súmale **lo que faltaría si no hubiera muros**:

```{anywidget} ../widgets/laberinto.mjs
{"titulo":"Con brújula","etiqueta":"A fondo · La brújula","idea":"Un muro en medio de un campo. Compara cuántas casillas mira cada una.","mapa":[".................",".........#.......",".........#.......",".........#.......","..A......#....B..",".........#.......",".........#.......",".........#.......","................."],"maneras":["ola","brujula"]}
```

Las dos encuentran un camino de 20 pasos. La ola mira 142 casillas, y la brújula, **68**.

No falla por la misma razón que en [Podar](13-podar.md): la cuenta de lo que falta es optimista. Nunca dice más de lo que de verdad queda. Se llama **A\***, «a estrella».

::::

## Conexiones

- Coger siempre el más cercano es ser [goloso](14-goloso.md). Aquí acierta siempre, y acabas de ver por qué.
- Si todas las calles tardan lo mismo, los sitios se cierran por olas. La ola era un caso particular.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"sage","ruta":"/capitulos/grafos","texto":"Un mapa de Sage, y su camino más corto con una sola orden."}]}
```

## La grieta

Un coche eléctrico gasta batería al subir, y recupera al bajar.

Del pueblo al valle, por la carretera de abajo, gasta 5. Por la cima gasta 8 subiendo, y bajando recupera 6. **En total, 2.**

```{anywidget} ../widgets/taller.mjs
{"titulo":"La batería","etiqueta":"La grieta","idea":"Las tres carreteras, con lo que gastan. Bajar de la cima cuesta −6. Mira cuánto dice que hay hasta el valle.","archivo":"datos/23/taller.json","ejemplos":["bateria"]}
```

Dice 5. Ha cerrado el valle en cuanto era el más cercano, y ya no lo vuelve a mirar.

La promesa era que los demás pendientes estaban más lejos, y que por ahí **solo se podía empeorar**. Con una carretera que devuelve, es mentira. Este programa necesita que ningún tramo sea negativo.

## Ejercicios

1. **A mano.** En el barrio, ¿a cuántos minutos del puerto está cada sitio?
2. **Cortada.** Cierran la calle del parque a la plaza. ¿Cuánto se tarda ahora de casa a la estación?
3. **Semáforos.** Ponen un semáforo en cada calle, y todas tardan 3 minutos más. ¿El mejor camino a la estación sigue siendo el mismo?
4. **Solo una.** Te da igual todo menos la estación. ¿Cuándo puedes parar?
5. **Quedar.** Tú sales de casa, y una amiga, de la estación. ¿En qué sitio os encontráis antes?
6. **Por dónde.** El programa dice cuántos minutos, pero no por dónde. ¿Qué tendría que apuntar?

::::{div}
:class: afondo

7. **Con negativos.** Otro algoritmo repasa todas las carreteras, una y otra vez, mientras alguna cuenta mejore. Si hay n sitios y ningún círculo que devuelva batería, ¿cuántas vueltas hacen falta como mucho?
8. **Sin atascos.** Cada calle tiene una probabilidad de estar libre, y quieres el camino con más probabilidad de encontrarlas todas libres. Hay que multiplicar, y el programa suma. ¿Qué haces?

::::

## Solucionario

1. Museo 3, estación 4, plaza 6, parque 9, mercado 11, escuela 11 y casa 13.
2. Son 18, por el mercado, la plaza y el puerto.
3. No. El de antes tiene cuatro calles y sube a 29. El de la plaza directa tiene tres, y se queda en 28.
4. Cuando se cierre. Antes no: aunque ya tenga un número, todavía puede mejorar.
5. En la plaza, a los 10 minutos. Tú llegas en 7, y tu amiga, en 10. Lanza el programa desde los dos sitios, y busca dónde es menor el mayor de los dos.
6. Desde qué sitio le llegó a cada uno su mejor cuenta. Después se vuelve hacia atrás, como en la ola.

::::{div}
:class: afondo

7. Hacen falta n − 1. El mejor camino no repite sitio, así que tiene como mucho n − 1 tramos, y cada vuelta deja bien puesto al menos uno más.
8. Cambia cada probabilidad por su logaritmo con el signo cambiado. Multiplicar pasa a ser sumar, y lo más probable, lo más corto. Como las probabilidades no pasan de 1, no sale ningún número negativo.

::::
