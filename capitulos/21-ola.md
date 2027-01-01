---
title: "Ola a ola"
subtitle: ¿Por dónde se sale antes?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Tiras una piedra a un estanque. La ola llega primero a lo que está cerca, después a lo que está un poco más lejos, y nunca se salta nada.

Si en medio hay un muro, lo rodea. Y llega al otro lado por donde antes se puede.

## La pregunta

Estás a la entrada de un laberinto. **¿Cuál es el camino más corto hasta la salida?** No lo ves desde arriba, y hay callejones que no llevan a ninguna parte.

## La idea

Sé la ola:

| Ola | Qué casillas son |
|---|---|
| **0** | La entrada |
| **1** | Las que están al lado |
| **2** | Las que están al lado de esas, si no las habías tocado ya |
| … | Y así hasta la salida |

**La primera vez que la ola toca un sitio, ha llegado por uno de los caminos más cortos.** Si hubiera otro mejor, lo habría tocado una ola anterior.

## Construcción

### 1 · El laberinto

:::{tip} Predice
¿Cuántas de las 62 casillas libres mirará antes de llegar a la salida?
:::

```{anywidget} ../widgets/laberinto.mjs
{"titulo":"La ola","etiqueta":"1 · El laberinto","idea":"Cada número es la ola que ha llegado. Toca una casilla para poner o quitar un muro.","mapa":["A#.........",".###.#.###.",".......#...",".#.#.#.#.##",".#.#.#.#...",".#.###.###.",".#.....#...",".#######.##","..........B"],"maneras":["ola"]}
```

La salida está a 18 pasos. Para saberlo ha mirado 55 casillas, callejones incluidos.

¿Y por dónde era? Cada casilla recuerda **desde cuál la tocaron**. Empiezas en la salida y vas tirando del hilo hacia atrás.

### 2 · El programa

La ola va por orden: primero salen los que llevan más tiempo esperando. Eso es una [cola](17-pila.md).

```python
def ola(mapa, inicio):
    pasos = {inicio: 0}
    cola = deque([inicio])
    while cola:
        aqui = cola.popleft()
        for otro in mapa[aqui]:
            if otro not in pasos:
                pasos[otro] = pasos[aqui] + 1
                cola.append(otro)
    return pasos
```

Cada sitio se apunta **al meterlo en la cola**, y no al sacarlo. Así nadie entra dos veces.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Un barrio","etiqueta":"2 · Taller","idea":"¿A cuántas calles está cada sitio de casa? Cambia el punto de salida.","archivo":"datos/21/taller.json","ejemplos":["ola"]}
```

### 3 · Sin tener el mapa

El programa no necesita el mapa entero. Le basta con saber **a dónde se puede ir desde aquí**.

El del lobo no estaba dibujado en ninguna parte. Aquí se va descubriendo solo:

```{anywidget} ../widgets/taller.mjs
{"titulo":"El lobo, la cabra y la col","etiqueta":"3 · Taller","idea":"Cada línea de la respuesta es dónde están el barquero, el lobo, la cabra y la col: 0 es esta orilla, y 1, la otra.","archivo":"datos/21/taller.json","ejemplos":["rio"]}
```

Son 7 viajes, y nadie le ha explicado que la cabra tenía que volver. Con menos no se puede: lo habría encontrado una ola anterior.

### 4 · Cuánto cuesta

Cada sitio entra una vez en la cola, y cada calle se mira dos veces, una desde cada punta. Nada más.

En una ciudad cuadriculada, de una esquina a la contraria, sin pasar dos veces por el mismo sitio:

| Esquinas | Caminos distintos | Pasos de la ola |
|---|---|---|
| 9 | 12 | 95 |
| 16 | 184 | 178 |
| 25 | 8512 | 287 |
| 36 | 1 262 816 | **422** |

Los caminos se disparan. La ola, no: con 10 000 esquinas son 129 202 pasos.

```{anywidget} ../widgets/adivina.mjs
{"titulo":"De amigo en amigo","etiqueta":"4 · La ola más grande","idea":"En 2011 se midió Facebook entero: 721 millones de personas.","pregunta":"Entre dos personas cualesquiera, ¿cuántas amistades había que cruzar, de media?","opciones":["Menos de 5","Unas 20","Más de 100","Más de 1000"],"acierto":0,"maximo":20,"barras":[{"nombre":"Lo que se midió","n":4.74,"texto":"4,74"},{"nombre":"Veinte, para comparar","n":20,"texto":"20"}],"nota":"Cada ola es enorme. Con cien amigos por persona, si no se repitieran, la segunda ola ya serían 10 000, y la cuarta, cien millones."}
```

Lo cuentan [quienes lo midieron](https://arxiv.org/abs/1111.4570).

::::{div}
:class: afondo

### Desde los dos lados

Cada sitio lleva a otros diez, y la meta está a 6 olas. Saliendo de un solo lado, miras 1 + 10 + 100 + … hasta 1 111 111 sitios.

Ahora lanza **dos olas a la vez**, una desde la salida y otra desde la meta. Se encuentran a mitad de camino, a 3 olas de cada una. Son 1111 sitios por lado: **2222**.

Quinientas veces menos, y el camino es igual de corto.

::::

## Conexiones

- Para llenar el cubo de pintura, separar piezas o mirarlo todo también sirve la ola. Hay otra manera de recorrer, que se escribe en cinco líneas: ir [hasta el fondo](22-fondo.md).
- Las jarras, el lobo y los rompecabezas de mover fichas son el mismo programa. Solo cambia la función que dice a dónde se puede ir.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"go","ruta":"/capitulos/recolector","texto":"El recolector de basura: marcar todo lo que se alcanza, y tirar lo demás."},{"libro":"sql","ruta":"/capitulos/with","texto":"Seguir una cadena, vuelta a vuelta, con una sola consulta."}]}
```

## La grieta

De casa a la estación, la ola dice 3 calles: por el parque y la escuela.

Pero no todas las calles son iguales. Ese camino son 4 + 7 + 12 = **23 minutos**.

Hay otro con cuatro calles, por el parque, la plaza y el puerto. Son 4 + 3 + 6 + 4 = **17**.

La ola no se ha equivocado: ha contestado a otra pregunta. **Cuenta calles, no minutos.** Para los minutos hace falta [otra idea](23-camino.md).

## Ejercicios

1. **A mano.** En el barrio del taller, ¿qué sitios están a dos calles de la plaza?
2. **Tres salidas.** El laberinto tiene tres salidas y quieres la más cercana. ¿Lanzas la ola tres veces?
3. **Bomberos.** Hay cuatro parques de bomberos. Quieres saber a cuántas calles está cada casa del más cercano. ¿Cómo lo harías con una sola ola?
4. **El caballo.** En un tablero de ajedrez, ¿cuántos saltos necesita un caballo para ir de una esquina a la contraria?
5. **Cuatro litros.** Con una jarra de 3 y otra de 5, ¿cuántos movimientos hacen falta para tener 4 litros?
6. **Tarde.** Alguien apunta cada sitio al sacarlo de la cola, en vez de al meterlo. En una cuadrícula de 49 esquinas, ¿qué pasa?

::::{div}
:class: afondo

7. **Cuántos hay.** De casa a la estación hay varios caminos de tres calles. ¿Cómo los contarías sin escribirlos?
8. **Nunca se cuela.** ¿Por qué la cola no saca nunca un sitio de la ola 5 antes que uno de la 4?

::::

## Solucionario

1. El museo y la estación. A los demás se llega con una.
2. No. Con una basta: la primera salida que toque es la más cercana.
3. Metiendo los cuatro parques en la cola al principio, todos con un 0. Es una ola que sale de cuatro sitios a la vez.
4. Hacen falta 6. Cada punto es una casilla, y cada línea, un salto.
5. También 6. Llena la de 5, echa 3 en la otra, vacía la pequeña y pásale los 2 que quedan. Llena otra vez la de 5 y acaba de llenar la pequeña, que solo admite 1: en la grande quedan 4.
6. El resultado es el mismo, pero un sitio entra en la cola una vez por cada camino corto que llega a él. Entran 3431 veces, y no 49.

::::{div}
:class: afondo

7. Son 3. Además de la ola, cada sitio guarda cuántos caminos llegan a él: la suma de los que traen sus vecinos de la ola anterior.
8. Al principio solo está la ola 0. Mientras salen los de una ola, entran los de la siguiente, y siempre detrás. Así que en la cola hay como mucho dos olas, y en orden.

::::
