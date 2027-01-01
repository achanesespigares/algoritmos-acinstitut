---
title: "Hasta el fondo"
subtitle: ¿Queda algo por mirar?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Buscas las llaves. No miras un poco en cada habitación: entras en una, abres un cajón, y dentro hay una caja. Abres la caja.

Cuando ya no queda nada dentro, cierras y vuelves al cajón. Después, a la habitación. Y solo entonces pasas a la siguiente.

## La pregunta

Una ola está en muchos sitios a la vez. Tú no. **Dentro de un laberinto de verdad, ¿cómo lo recorres entero sin perderte ni dar vueltas?**

## La idea

Sigue adelante mientras puedas. Si no hay nada nuevo, **un paso atrás**, y mira otra vez.

| | Ola a ola | Hasta el fondo |
|---|---|---|
| **Sigue por** | Lo que más lleva esperando | Lo último que has visto |
| **Se guarda en** | Una cola | Una pila |
| **Encuentra** | El camino más corto | Un camino, el que sea |
| **Sirve para** | Distancias | Mirarlo todo, separar trozos, poner en orden |

Lo que guardas es el hilo que te lleva de vuelta a la entrada.

## Construcción

### 1 · El mismo laberinto

:::{tip} Predice
Siempre prueba derecha, abajo, izquierda y arriba, por ese orden. ¿Encontrará el camino de 18 pasos?
:::

```{anywidget} ../widgets/laberinto.mjs
{"titulo":"El hilo","etiqueta":"1 · El laberinto","idea":"Avanza paso a paso. Después, compáralo con la ola.","mapa":["A#.........",".###.#.###.",".......#...",".#.#.#.#.##",".#.#.#.#...",".#.###.###.",".#.....#...",".#######.##","..........B"],"maneras":["fondo","ola"]}
```

Sale, pero por un camino de **30 pasos**. Ha vuelto atrás 11 veces. A cambio ha pisado 42 casillas, y la ola miraba 55.

### 2 · El programa

Una función que se llama a sí misma. La pila la pone Python:

```python
def fondo(mapa, aqui, vistos):
    vistos.add(aqui)
    for otro in mapa[aqui]:
        if otro not in vistos:
            fondo(mapa, otro, vistos)
```

Cuando `fondo` no encuentra nada nuevo, termina, y el programa vuelve a donde estaba. Eso es el paso atrás.

### 3 · ¿Cuántos trozos hay?

Ya se pueden contar las piezas de los [dos triángulos](20-dibujar.md). Coge un punto y ve hasta el fondo: has recorrido una pieza entera. ¿Queda alguno sin ver? Pues hay otra.

```python
def trozos(mapa):
    vistos = set()
    cuantos = 0
    for punto in mapa:
        if punto not in vistos:
            cuantos = cuantos + 1
            fondo(mapa, punto, vistos)
    return cuantos
```

```{anywidget} ../widgets/taller.mjs
{"titulo":"¿Está en una pieza?","etiqueta":"3 · Taller","idea":"Cada punto, con sus vecinos. Une los dos triángulos y mira qué dice.","archivo":"datos/22/taller.json","ejemplos":["trozos"]}
```

El cubo de pintura de un programa de dibujo hace lo mismo: desde donde tocas, hasta el fondo, mientras el color sea igual.

```{anywidget} ../widgets/cubo.mjs
{"titulo":"El cubo de pintura","etiqueta":"3 · Las zonas","idea":"Este dibujo tiene seis zonas. Píntalas, y después abre un agujero.","dibujo":["################","#...#..........#","#...#...##.....#","#..#...#..#....#","###...#....#...#","#....#......#..#","#...##########.#","#....#......#..#","#....#.####.#..#","#....#.#..#.#..#","#....#.#..#.#..#","################","#..............#","################"],"agujero":[2,4]}
```

### 4 · ¿Qué va antes?

Para cuajar una tortilla hay que mezclar. Para mezclar, freír. Para freír, cortar. Y para cortar, pelar.

```{anywidget} ../widgets/antes.mjs
{"titulo":"Una tortilla de patatas","etiqueta":"4 · El orden","idea":"Toca las cosas en el orden en que las harías. Después, deja que lo haga el programa.","casos":[{"nombre":"Una tortilla","antes":{"servir":["cuajar","poner la mesa"],"cuajar":["mezclar"],"mezclar":["freír","batir los huevos"],"freír":["cortar","calentar el aceite"],"cortar":["pelar"],"pelar":[],"batir los huevos":[],"calentar el aceite":[],"poner la mesa":[]}}]}
```

El programa empieza por la primera de la lista, «servir». Y antes de apuntarla va hasta el fondo de **todo lo que necesita**:

```python
def orden(antes):
    hecho = []
    def pon(cosa):
        if cosa not in hecho:
            for previa in antes[cosa]:
                pon(previa)
            hecho.append(cosa)
    for cosa in antes:
        pon(cosa)
    return hecho
```

```{anywidget} ../widgets/taller.mjs
{"titulo":"El orden, en Python","etiqueta":"4 · Taller","idea":"Añade «sacar la foto», después de cuajar y antes de servir.","archivo":"datos/22/taller.json","ejemplos":["orden"]}
```

Así se decide qué se instala antes en un ordenador, o qué celda de una hoja de cálculo hay que calcular primero.

::::{div}
:class: afondo

### Fabricar laberintos

Dale la vuelta: en vez de salir de uno, hazlo. Empieza con todas las salas cerradas. Ve hasta el fondo **eligiendo al azar**, y cada vez que entres en una sala nueva, tira el tabique.

```{anywidget} ../widgets/excava.mjs
{"titulo":"Excavar","etiqueta":"A fondo · El laberinto","idea":"Setenta salas cerradas. Avanza poco a poco, o de golpe.","filas":7,"columnas":10}
```

Son 70 salas y 69 tabiques tirados: uno por cada sala nueva, menos la primera. Nunca sobra ninguno. Por eso entre dos salas hay siempre **un camino, y solo uno**.

::::

## Conexiones

- [Volver atrás](12-atras.md) era esto mismo, en un mapa que no cabe dibujado: cada punto es un tablero a medio poner.
- Los laberintos excavados unen todas las salas con lo mínimo. [Unir pueblos](24-unir.md) con el mínimo cable se le parece mucho.

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"docker","ruta":"/capitulos/orden","texto":"Qué contenedor tiene que arrancar antes, y qué pasa si no está listo."},{"libro":"sql","ruta":"/capitulos/with","texto":"Qué cursos van antes que otro, siguiendo la cadena."}]}
```

## La grieta

Para abrir una cuenta te piden el contrato de trabajo. Para el contrato, el padrón. Para el padrón, el alquiler. Y para alquilar, la cuenta.

```{anywidget} ../widgets/antes.mjs
{"titulo":"El papeleo","etiqueta":"La grieta","idea":"Inténtalo tú primero.","casos":[{"nombre":"El papeleo","antes":{"cuenta":["contrato"],"contrato":["padrón"],"padrón":["alquiler"],"alquiler":["cuenta"]}}]}
```

El programa de la tortilla, con esto, da vueltas hasta que Python se queja. Así que alguien lo «arregla»: apunta cada papel **al entrar**, para no mirarlo dos veces.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Un orden que no existe","etiqueta":"La grieta","idea":"Ya no se cuelga. Mira lo que contesta, y comprueba el primero de la lista.","archivo":"datos/22/taller.json","ejemplos":["papeleo"]}
```

Dice que empieces por el alquiler. Pero para el alquiler hacía falta la cuenta, y es la última. **No hay ningún orden posible, y el programa ha dado uno sin avisar.**

Hacen falta dos marcas, y no una: «estoy en ello» y «hecho». Si yendo hacia el fondo te encuentras con algo en lo que **todavía estás**, has dado la vuelta. Es un círculo, y hay que decirlo.

## Ejercicios

1. **A mano.** En el barrio del [capítulo anterior](21-ola.md), sal de casa y ve hasta el fondo, mirando los vecinos en el orden en que están escritos. ¿En qué orden los visitas?
2. **¿Ola o fondo?** a) Gente a dos amistades de ti. b) Cuántas islas hay en un mapa. c) Si un sudoku tiene solución. d) El viaje con menos transbordos.
3. **Piezas.** Hay 10 personas y 7 amistades. Como poco, ¿cuántos grupos separados hay?
4. **Dos en la cocina.** Tú estás pelando patatas. ¿Qué puede hacer mientras tanto la otra persona?
5. **Cambia una palabra.** En el programa de la ola, pon `pop` donde dice `popleft`. Visita todos los sitios. ¿Qué es lo que ya no vale?
6. **Tabiques.** Excavas un laberinto de 100 salas. ¿Cuántos tabiques tiras?

::::{div}
:class: afondo

7. **Un pasillo largo.** Con un pasillo de 5000 casillas en fila, `fondo` falla. ¿Por qué? ¿Cómo lo arreglas?
8. **Un solo camino.** ¿Por qué en un laberinto excavado no puede haber dos caminos entre las mismas salas?

::::

## Solucionario

1. Casa, parque, plaza, mercado, museo, puerto, estación y escuela.
2. Ola, fondo, fondo y ola. En la b sirven las dos: solo hay que mirarlo todo.
3. Tres. Cada amistad junta dos grupos como mucho, así que 10 − 7 = 3.
4. Batir los huevos, calentar el aceite o poner la mesa. Ninguna espera a las patatas.
5. Los números. Al museo le sale un 3, y está a 2 calles. Ya no van por olas.
6. Son 99.

::::{div}
:class: afondo

7. Cada casilla es una llamada que espera a la siguiente, y Python no deja que esperen tantas: da un `RecursionError`. Se arregla llevando tú la pila, con una lista.
8. Cada sala se abrió una vez, desde una que ya estaba abierta. Para que hubiera dos caminos haría falta un tabique tirado entre dos salas ya abiertas, y eso no se hace nunca.

::::
