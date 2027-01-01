---
title: "Volver atrás"
subtitle: ¿Cómo salgo de un callejón?
---

```{anywidget} ../widgets/rutas.mjs
{}
```

## Punto de partida

Estás haciendo un sudoku con lápiz. En una casilla dudas entre el 1 y el 7. Pones el 1, a ver qué pasa, y sigues.

Diez casillas después hay una en la que no cabe nada. Alguna de las que pusiste estaba mal.

## La pregunta

Borrarlo todo sería una pena. **¿Hasta dónde hay que borrar?**

## La idea

| Con el lápiz | En un algoritmo |
|---|---|
| Pones el primero que cabe | **Elegir** |
| Pasas a la casilla siguiente | **Seguir**, con el mismo problema más pequeño |
| Borras el último, y pruebas otro | **Deshacer** |

Solo se borra **la última decisión**. Si tampoco hay otra que probar ahí, se borra la anterior. Y así.

Se le llama *backtracking*: vuelta atrás. **Es probarlo todo, pero sin volver a empezar cada vez.**

## Construcción

### 1 · Las reinas

En el ajedrez, una reina ataca en su fila, en su columna y en sus dos diagonales. ¿Se pueden poner cuatro reinas en un tablero de 4 por 4 sin que se ataquen?

:::{tip} Predice
Si pones la primera en una esquina, ¿llegarás al final?
:::

```{anywidget} ../widgets/reinas.mjs
{"titulo":"Que no se ataquen","etiqueta":"1 · Las reinas","idea":"Toca una casilla de la fila marcada. Cuando no quede ninguna libre, vuelve atrás.","tallas":[4,5,6,8],"maneras":{"4":2,"5":10,"6":4,"8":92}}
```

Con la primera en la esquina no hay manera. No lo sabías al ponerla. Lo has sabido al llegar a un callejón y volver.

### 2 · El programa

```python
def coloca(puestas):
    if len(puestas) == N:
        return True
    for columna in range(N):
        if cabe(puestas, columna):
            puestas.append(columna)
            if coloca(puestas):
                return True
            puestas.pop()
    return False
```

Busca las tres palabras. `append` es elegir. `coloca(puestas)` es seguir. Y `pop` es **deshacer**: quitar la reina para que la siguiente columna se pruebe con el tablero como estaba.

```{anywidget} ../widgets/ramas.mjs
{"titulo":"El árbol que dibuja el programa","etiqueta":"2 · Cuatro reinas","idea":"Cada círculo es una reina, con su columna. Lo discontinuo ya se ha descartado.","archivo":"datos/12/ramas.json"}
```

Ocho reinas puestas y cuatro quitadas. El dibujo es un **árbol**: cada decisión abre ramas, y volver atrás es subir por la rama hasta la última bifurcación.

### 3 · Cuánto se ahorra

En un tablero de verdad, de 8 por 8, hay 92 maneras de poner ocho reinas. ¿Cuánto hay que mirar para encontrarlas todas?

| Cómo se busca | Tableros que se miran |
|---|---|
| Ocho casillas cualesquiera | 4 426 165 368 |
| Una reina en cada fila | 16 777 216 |
| Volviendo atrás | **2057** |

La segunda línea ya es una buena idea: si en cada fila va una, no hace falta probar dos en la misma.

La tercera gana porque **no espera al final para darse cuenta**. Si las dos primeras ya se atacan, no mira ninguno de los 262 144 tableros que empiezan así.

### 4 · El sudoku

Es el mismo programa. Cambia lo que se elige, un número en vez de una columna, y cambia la regla de `cabe`.

```{anywidget} ../widgets/sudoku.mjs
{"titulo":"Lápiz y goma","etiqueta":"4 · El sudoku","idea":"El programa escribe el primer número que cabe, y borra cuando se atasca.","archivo":"datos/12/sudoku.json"}
```

Tenía 49 huecos, y ha escrito 132 números. Los 83 de más los ha borrado. Una persona no lo haría así: se cansaría. Un ordenador tarda un suspiro.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Volver atrás, en Python","etiqueta":"4 · Taller","idea":"En las reinas, cambia la N. En el sudoku, escribe el de tu periódico, con 0 en los huecos.","archivo":"datos/12/taller.json","ejemplos":["reinas","sudoku"]}
```

::::{div}
:class: afondo

### Todas, y no la primera

Para encontrar todas las maneras, el programa no se para al llegar al final. Apunta la que ha encontrado, deshace y sigue como si hubiera fallado.

Con ocho reinas salen 92. Muchas son la misma vista en un espejo, o con el tablero girado. Si esas se cuentan como una sola, quedan **12**.
::::

## Conexiones

- [Probarlo todo](03-todo.md) fabrica un caso entero y lo mira al final. Aquí se mira mientras se fabrica.
- Cortar una rama porque ya no cabe es la poda más sencilla. Hay otras mejores, en el [capítulo siguiente](13-podar.md).
- El `append` al elegir y el `pop` al deshacer son una [pila](17-pila.md): sale siempre lo último que entró.
- Recorrer un mapa hasta el fondo, y volver cuando no hay salida, es lo mismo: ir [hasta el fondo](22-fondo.md).

```{anywidget} ../widgets/hilo.mjs
{"hilos":[{"libro":"python","ruta":"/capitulos/listas-a-fondo","texto":"Dos nombres para la misma lista: lo que hay detrás de la grieta de este capítulo."},{"libro":"c","ruta":"/capitulos/arboles","texto":"Un árbol guardado en la memoria, y las maneras de recorrerlo."}]}
```

## La grieta

Lo que se olvida siempre es deshacer. Quita la línea de `puestas.pop()` y pide seis reinas. Dice `False`: no hay manera. **Y sí la hay.** Las reinas de los callejones se han quedado en el tablero, estorbando.

El otro fallo se esconde mejor. Quieres guardar todas las soluciones, y escribes esto:

```python
soluciones.append(puestas)
```

Con seis reinas hay cuatro maneras, y salen cuatro. Ahora míralas: `[[], [], [], []]`. **Están vacías.**

No has guardado cuatro tableros. Has guardado cuatro veces **el mismo**, y el programa lo ha seguido usando hasta dejarlo vacío. Hay que guardar una copia: `puestas[:]`.

```{anywidget} ../widgets/taller.mjs
{"titulo":"Cuatro soluciones vacías","etiqueta":"La grieta","idea":"Arréglalo: guarda `puestas[:]` en vez de `puestas`.","archivo":"datos/12/taller.json","ejemplos":["todas"]}
```

## Ejercicios

1. **Cinco.** ¿Cuál es la primera manera que encuentra el programa con cinco reinas? ¿Cuántas veces vuelve atrás?
2. **Dos y tres.** ¿Se puede con dos reinas en un tablero de 2 por 2? ¿Y con tres en uno de 3 por 3?
3. **Paréntesis.** Escribe todas las maneras de colocar tres paréntesis que abren y tres que cierran, sin que se cierre ninguno que no esté abierto. ¿Cuándo puedes poner cada uno?
4. **Pagar justo.** Tienes monedas de 8, 6, 5, 4 y 3, una de cada. ¿De cuántas maneras pagas 15?
5. **Mirar al final.** Otro programa pone cuatro reinas en un tablero de 4 por 4, una en cada fila, y solo al final mira si se atacan. ¿Cuántos tableros mira para encontrar todas las maneras?
6. **¿Por dónde empiezas tú?** El programa rellena los huecos en orden. ¿Por qué hueco empezaría una persona?

::::{div}
:class: afondo

7. **Torres.** Las torres solo atacan en fila y columna. ¿De cuántas maneras se ponen ocho sin que se ataquen?
8. **La mitad.** ¿Cómo encontrarías las 92 mirando solo la mitad del árbol?
::::

## Solucionario

1. `[0, 2, 4, 1, 3]`. Ninguna: le sale a la primera.
2. No, en ninguno de los dos casos. Lo dice el programa con `N = 2` y con `N = 3`, y a mano se ve enseguida.
3. Cinco: `((()))`, `(()())`, `(())()`, `()(())` y `()()()`. Puedes abrir si no has abierto ya tres. Puedes cerrar si hay alguno abierto.
4. De dos: 8 + 4 + 3 y 6 + 5 + 4.
5. 256, que son 4·4·4·4. Volviendo atrás, se miran 17.
6. Por el que tiene menos opciones. Si en uno solo cabe un número, no hay nada que dudar. En este sudoku, eligiendo siempre ese, el programa escribe 49 números y no borra ninguno.

::::{div}
:class: afondo

7. De 40 320. La primera tiene 8 columnas, la segunda 7, la tercera 6: 8·7·6·5·4·3·2·1.
8. Prueba solo las cuatro primeras columnas en la primera fila. Salen 46. Las otras 46 son las mismas en un espejo.
::::
